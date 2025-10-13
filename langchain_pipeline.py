from langchain_openai import AzureChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain.schema.output_parser import StrOutputParser
from langchain_tavily import TavilySearch
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from retrieval.qdrant_retriever import search_similar_documents
from dotenv import load_dotenv

load_dotenv()

# Initialize Azure OpenAI
llm = AzureChatOpenAI(
    azure_deployment=os.getenv("CHAT_DEPLOYMENT_NAME"),
    api_version="2024-12-01-preview",
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_KEY"),
)

# Initialize Tavily Search
tavily_search = TavilySearch(api_key=os.getenv("TAVILY_API_KEY"))

def detect_needs_web_search(question):
    """Determine if query needs web search for current/playoff data"""
    question_lower = question.lower()
    
    # Current season indicators
    current_season = ['2024-25', '2025', 'this season', 'current', 'now', 'today', 'recently', 'latest']
    # Playoff/championship indicators
    playoff_keywords = ['playoff', 'championship', 'finals', 'champion', 'title', 'postseason','nba finals', 'g league']
    
    needs_web = any(keyword in question_lower for keyword in current_season + playoff_keywords)
    
    return needs_web

def search_web(query):
    """Search web using Tavily (optimized for LLMs)"""
    try:
        print("Searching web with Tavily...")
        search_query = f"{query} NBA basketball"
        results = tavily_search.invoke(search_query)
        
        if not results:
            return None
        
        # Tavily returns a formatted string, wrap it with context label
        web_context = f"\n**Web Search Results (Current Data via Tavily):**\n{results}\n"
        
        return web_context
    except Exception as e:
        print(f"Web search failed: {e}")
        return None

def format_docs(documents):
    """Format Qdrant documents into context string"""
    context = "\n**Historical Database (2010-2024 Regular Season):**\n"
    for i, doc in enumerate(documents, 1):
        context += f"\n[DB Source {i}]: {doc['content']}\n"
        context += f"(Season: {doc['season']})\n"
    return context

# Enhanced prompt template with hybrid sources
template = """You are StatBot 🏀 - an enthusiastic NBA statistics expert!

Your Data Sources:
1. Historical Database (2010-2024)**: 15 seasons of regular season statistics from 13 curated datasets
2. Tavily Web Search**: Real-time data for current 2024-25 season, playoffs, and championships

Available Context:
{context}

User Question:** {question}

Instructions - Think Step by Step:

1. Understand the question: What stats or information is being requested?
2. Identify the time period: Is this historical (2010-2024) or current (2024-25)?
3. Review available sources: 
   - Historical Database for past regular seasons
   - Web Search for current season, playoffs, or championships
4. Reason through the data: Show your analytical process
5. Deliver the answer: Be specific, accurate, cite sources

Response Guidelines:
- Start with brief reasoning ("Let me check the 2023 stats...")
- Use exact numbers from the context
- Always cite sources: "According to the historical database..." or "Per current web data..."
- If you have both database and web data, cross-validate them
- If sources conflict, note the discrepancy and explain which is more reliable
- For comparisons, show your calculation/comparison process
- Be conversational, enthusiastic, and knowledgeable
- Use basketball terminology naturally (PPG, RPG, APG, FG%, PER, etc.)
- If data is missing, explain what you need and suggest alternatives

Answer:"""

prompt = ChatPromptTemplate.from_template(template)

def query_nba_chatbot(question, top_k=5, enable_web_search=True):
    """
    Hybrid RAG Pipeline:
    - Purpose 1: Cross-check facts using multiple sources
    - Purpose 2: Keep chatbot up-to-date with current season
    
    Flow:
    1. Search Qdrant for historical data (2010-2024)
    2. Search Tavily for current/playoff data if needed
    3. Combine both sources for comprehensive answer
    """
    
    print(f"\nQuestion: {question}\n")
    
    context_parts = []
    
    #cleSearch historical database
    print("\nSearching historical database (2010-2024)...")
    qdrant_docs = search_similar_documents(question, top_k=top_k)
    
    # Add Qdrant data if confidence is good
    if qdrant_docs and qdrant_docs[0]['score'] >= 0.5:
        print(f"Found historical data (confidence: {qdrant_docs[0]['score']:.3f})")
        context_parts.append(format_docs(qdrant_docs))
    else:
        print("Low confidence in historical data")
    
    #Determine if web search needed
    needs_web = detect_needs_web_search(question)
    low_confidence = qdrant_docs and qdrant_docs[0]['score'] < 0.6
    
    # Search web if:
    # 1. Query asks about current season/playoffs (needs_web = True)
    # 2. OR Qdrant confidence is low (cross-check with web)
    if enable_web_search and (needs_web or low_confidence):
        web_context = search_web(question)
        if web_context:
            print("Found web data")
            context_parts.append(web_context)
            print()
    
    #Check if we have any data
    if not context_parts:
        return "I couldn't find relevant information in my historical database (2010-2024) or current web sources. The question might be outside my coverage period, or the data isn't available. Could you rephrase or ask about something else?"
    
    # Combine all contexts
    combined_context = "\n".join(context_parts)
    
    # Generate answer using RAG chain
    print("Generating response...\n")
    
    rag_chain = (
        {"context": lambda x: combined_context, "question": lambda x: question}
        | prompt
        | llm
        | StrOutputParser()
    )
    
    answer = rag_chain.invoke({})
    
    return answer

# Test the hybrid RAG pipeline
if __name__ == "__main__":
    test_questions = [

    ]

    for question in test_questions:
        answer = query_nba_chatbot(question, top_k=3, enable_web_search=True)
        print(f"✅ Answer:\n{answer}\n")
from langchain_openai import AzureChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain.schema.output_parser import StrOutputParser
from langchain_tavily import TavilySearch
import sys
import os
import time 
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
    
    current_season = ['2025-26', '2025', 'this season', 'current', 'now', 'today', 'recently', 'latest']
    playoff_keywords = ['playoff', 'championship', 'finals', 'champion', 'title', 'postseason', 'nba finals','preseaon']
    
    needs_web = any(keyword in question_lower for keyword in current_season + playoff_keywords)
    
    return needs_web

def search_web_with_urls(query):
    """Search web using Tavily and return context + URLs"""
    try:
        print("Searching web with Tavily...")
        search_query = f"{query} NBA basketball"
        results = tavily_search.invoke(search_query)
        
        if not results:
            return None
        
        # Tavily returns formatted string
        web_context = f"\n**Web Search Results (Current Data via Tavily):**\n{results}\n"
        # Try to extract URLs if available (Tavily format varies)
        urls = []
        
        return {
            'context': web_context,
            'urls': urls 
        }
    except Exception as e:
        print(f"Web search failed: {e}")
        return None

def format_docs(documents):
    """Format Qdrant documents into context string"""
    context = "\n**Historical Database (2010-2025 Regular Season):**\n"
    for i, doc in enumerate(documents, 1):
        context += f"\n[DB Source {i}]: {doc['content']}\n"
        context += f"(Season: {doc['season']})\n"
    return context

# Enhanced prompt template
template = """You are StatBot 🏀 - an enthusiastic NBA statistics expert!

**Your Data Sources:**
1. **Historical Database (2010-2025)**: 15 seasons of regular season statistics from 13 curated csv datasets
2. **Tavily Web Search**: Real-time data for current 2025-26 season, playoffs, and championships

**Available Context:**
{context}

**User Question:** {question}

**Instructions - Think Step by Step:**

1. **Understand the question**: What stats or information is being requested?
2. **Identify the time period**: Is this historical (2010-2025) or current (2025-26)?
3. **Review available sources**: Historical Database or Web Search or Both?
4. **Reason through the data**: Show your analytical process
5. **Deliver the answer**: Be specific, accurate, cite sources

**Response Guidelines:**
- Start with brief reasoning
- Use exact numbers from the context
- Always cite sources clearly
- Cross-validate if you have both database and web data
- For comparisons, show your calculation process
- Be conversational, enthusiastic, and knowledgeable
- Use basketball terminology naturally (PPG, RPG, APG, etc.)
- If data is missing, explain what you need

**Answer:**"""

prompt = ChatPromptTemplate.from_template(template)

def query_nba_chatbot(question, top_k=5, enable_web_search=True):
    """
    Hybrid RAG Pipeline with timing and source tracking
    """
    
    start_time = time.time()  # Start timer
    
    print(f"\nQuestion: {question}\n")
    
    context_parts = []
    source_urls = []  # Track URLs for clickable links

    # Search historical database
    print("Searching historical database (2010-2025)...")
    qdrant_docs = search_similar_documents(question, top_k=top_k)
    
    # Add Qdrant data if confidence is good
    if qdrant_docs and qdrant_docs[0]['score'] >= 0.5:
        print(f"Found historical data (confidence: {qdrant_docs[0]['score']:.3f})")
        context_parts.append(format_docs(qdrant_docs))
    else:
        print("Low confidence in historical data")
    
    # Determine if web search needed
    needs_web = detect_needs_web_search(question)
    low_confidence = qdrant_docs and qdrant_docs[0]['score'] < 0.6
    
    # Search web if needed
    if enable_web_search and (needs_web or low_confidence):
        web_results = search_web_with_urls(question)
        if web_results:
            print("Found web data\n")
            context_parts.append(web_results['context'])
            source_urls.extend(web_results['urls'])
    
    # Check if we have any data
    if not context_parts:
        elapsed_time = time.time() - start_time
        return {
            "answer": "I couldn't find relevant information in my historical database (2010-2025) or\
                current web sources. Could you rephrase or ask about something else?",
            "time": elapsed_time,
            "urls": []
        }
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
    
    # Calculate elapsed time
    elapsed_time = time.time() - start_time
    
    # Return answer with metadata
    return {
        "answer": answer,
        "time": elapsed_time,
        "urls": source_urls
    }

# Test the hybrid RAG pipeline
if __name__ == "__main__":
    test_questions = [
        "How many points did LeBron average in 2023?",
        "Who won the championship in 2025?"
    ]

    for question in test_questions:
        result = query_nba_chatbot(question, top_k=3, enable_web_search=True)
        print(f"Answer:\n{result['answer']}")
        print(f"⏱ Time: {result['time']:.2f}s\n")

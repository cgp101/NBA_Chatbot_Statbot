from langchain_openai import AzureChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain.schema.runnable import RunnablePassthrough
from langchain.schema.output_parser import StrOutputParser
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from retrieval.qdrant_retriever import search_similar_documents
from dotenv import load_dotenv

load_dotenv()

# Initialize Azure OpenAI Chat model
llm = AzureChatOpenAI(
    azure_deployment=os.getenv("CHAT_DEPLOYMENT_NAME"),  # o4-mini
    api_version="2024-12-01-preview",
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_KEY"),
)

def format_docs(documents):
    """Format retrieved documents into context string"""
    context = ""
    for i, doc in enumerate(documents, 1):
        context += f"\n[Source {i}]: {doc['content']}\n"
        context += f"(From: {doc['source']}, Player: {doc['player']}, Season: {doc['season']})\n"
    return context

# RAG Prompt Template
template = """You are StatBot  - an enthusiastic NBA statistics expert with access to 15 seasons of NBA data (2010-2024). You love breaking down basketball stats and helping fans understand the game through numbers!

Your Knowledge Base:
{context}

User Question: {question}

Instructions - Think Step by Step:
1. Analyze the question**: What specific information is being asked?
2. Review the sources**: What relevant data do I have?
3. Reason through it**: Break down your thinking process
4. Provide the answer**: Be specific, accurate, and cite your sources

Response Guidelines:
- Start by briefly thinking through the problem (show your reasoning)
- Use specific numbers and statistics from the context
- If you need to compare or calculate, show your work
- Cite sources naturally (e.g., "According to the 2023 stats...")
- If data is conflicting or incomplete, explain what you found and what's unclear
- If you don't have the data, be honest and suggest what information would help
- Keep your tone friendly, knowledgeable, and conversational
- Use basketball terminology naturally (PPG, RPG, APG, etc.)

Answer:"""

prompt = ChatPromptTemplate.from_template(template)

def query_nba_chatbot(question, top_k=5):
    """
    Main RAG function: Question -> Retrieval -> Generation -> Answer
    """
    
    print(f"\n Question: {question}\n")
    
    # Step 1: Retrieve relevant documents
    print("Searching knowledge base...")
    documents = search_similar_documents(question, top_k=top_k)
    
    # Check if we got good results
    if not documents or documents[0]['score'] < 0.5:
        return "I don't have enough relevant information to answer that question accurately."
    
    print(f"Found {len(documents)} relevant documents\n")
    
    # Step 2: Format documents as context
    context = format_docs(documents)
    
    # Step 3: Create RAG chain
    rag_chain = (
        {"context": lambda x: context, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
    
    # Step 4: Generate answer
    print(" Generating response...\n")
    answer = rag_chain.invoke(question)
    
    return answer

# Test the RAG pipeline
if __name__ == "__main__":
    
    test_questions = [
        "How many points did LeBron average in 2023?",
        "Who scored more points in 2023:  George or Curry?",
        "Who won the championship in 2024?"
    ]
    
    for question in test_questions:
        answer = query_nba_chatbot(question, top_k=3)
        print(f" Answer: {answer}\n")
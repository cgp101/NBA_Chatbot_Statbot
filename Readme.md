### Description 
This is chatbot for NBA, ask anything related to NBA it will answer it 
This chatbot's data is limited to 1947 to 2025(July)

data source: https://www.kaggle.com/datasets/sumitrodatta/nba-aba-baa-stats

### Application Architure  
User Question (Streamlit UI)
    ↓
Azure OpenAI Embeddings (Query → Vector)
    ↓
Azure AI Search (Vector Search - Find relevant NBA data)
    ↓
LangChain RAG Pipeline (Retrieve context + Format prompt)
    ↓
Azure OpenAI GPT-4o (Generate natural language answer)
    ↓
Response with Citations (Display in Streamlit)



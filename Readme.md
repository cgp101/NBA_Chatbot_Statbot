### Description 
This is chatbot for NBA, ask anything related to NBA it will answer it 
This chatbot's data is limited to 1947 to 2025(July)

data source: https://www.kaggle.com/datasets/sumitrodatta/nba-aba-baa-stats

### Connecting to Azure 
This project connects with Storage Account in Microsoft Azure. This connection is achieved using access keys, with a reminder to rotate keys every 30 days to retain the safety and integrity of the data. There are many different ways this connection can be achieved such as using Service Principal or using SAS token. Access keys provide the simplest setup for development and learning environments, working directly with connection strings without requiring additional Azure AD configuration or token management.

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



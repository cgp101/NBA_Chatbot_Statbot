### Description 
AI-powered NBA statistics assistant using a hybrid RAG architecture with cross-validation and real-time web grounding.

StatBot is a conversational AI assistant that answers natural language questions about NBA statistics, player performance, team records, and awards. Built with a sophisticated hybrid Retrieval-Augmented Generation (RAG) architecture, StatBot intelligently combines:

- Historical database (2010-2025): 54,000+ curated documents from 13 NBA datasets.
- Real-time web search: Current 2025-26 season data and playoff information via Tavily API.
- Cross-validation: Automatically verifies facts across multiple sources for accuracy.
- Chain of Thought reasoning: Shows a step-by-step analytical process for transparency.

data source: https://www.kaggle.com/datasets/sumitrodatta/nba-aba-baa-stats

## Tech Stack
- Azure OpenAI (GPT-4o-mini, text-embedding-3-small)
- Qdrant Cloud (vector database)
- Tavily Search API (web grounding)
- LangChain (RAG orchestration)
- Streamlit (UI & deployment)
  
### Connecting to Azure 
This project integrates with Azure Storage Account and Azure OpenAI Service using access key authentication. Access keys provide straightforward connection setup through connection strings, eliminating the need for Azure Active Directory configuration or token management—ideal for development and portfolio environments.
Security Best Practice: Access keys should be rotated every 30 days to maintain data security and integrity. Keys are stored in environment variables and excluded from version control using a .gitignore file. 

Access keys were chosen for simplicity in a portfolio demonstration context. They enable rapid development iteration without a complex identity infrastructure. However, production deployments should implement Managed Identity or Service Principal authentication to follow enterprise security standards.

### Application Architecture 

<img width="7603" height="617" alt="Mermaid Chart - Create complex, visual diagrams with text -2025-10-13-231731" src="https://github.com/user-attachments/assets/d84fe79c-b21f-449b-95a9-9416fd52c14c" />

### Features

- 📊 15 seasons of NBA data (2010-2025)
- 🔍 Semantic search across 54K+ statistical records
- 🌐 Live web search for the current 2025-26 season
- 🧠 Chain of Thought reasoning
- 💬 Conversational StatBot persona
- 📝 Source citations for all answers

## Data Coverage
**Historical Database (Qdrant):**
- Time period: 2010-2025 (15 seasons)
- 13 CSV datasets from Kaggle
- 54,509 documents
- Regular season stats only

**Current Data (Tavily Web Search):**
- 2025-26 season (live)
- Playoff statistics
- Championships and awards

## Project Setup & Installation 
### Prerequisites
- Python 3.11 or higher
- Git
- Azure account (free tier available)
- Qdrant Cloud account (free tier)
- Tavily API account (free tier)


---
### Step 1: Clone Repository
```bash
git clone https://github.com/cgp101/NBA_Chatbot_Statbot.git
cd NBA_Chatbot_Statbot
```
---

### Step 2: Create Virtual Environment
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

---

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

---

### Step 4: Get API Keys & Credentials

#### 4.1 Azure OpenAI Service

1. **Create Azure OpenAI Resource:**
   - Go to [Azure Portal](https://portal.azure.com)
   - Create new resource → Search "Azure OpenAI"
   - Select region (closest to your location)
   - Choose a pricing tier based on your subscription 

2. **Deploy Models:**
   - Navigate to [Azure AI Foundry](https://ai.azure.com)
   - Go to Deployments → Deploy model
   - Deploy: `text-embedding-3-small` (name: text-embedding-3-small)
   - Deploy: `gpt-4o-mini` (name: o4-mini)
   - Note: You can use any model or embedding model that is suitable for a chatbot 

3. **Get Credentials:**
   - Go to your OpenAI resource → Keys and Endpoint
   - Copy: **Endpoint URL** and **Key 1**

---

#### 4.2 Qdrant Cloud

1. **Create Free Cluster:**
   - Sign up at [Qdrant Cloud](https://cloud.qdrant.io)
   - Click "Create Free Cluster"
   - Cluster name: your choice of name for the cluster
   - Select cloud provider: AWS/GCP (your preference)
   - Region: Closest to you

2. **Get Credentials:**
   - After cluster creation, go to the cluster dashboard
   - Copy: **Cluster URL** (format: `https://xyz.aws.cloud.qdrant.io`)
   - Copy: **API Key** from "Data Access" section

---

#### 4.3 Tavily Search API

1. **Sign Up:**
   - Go to [Tavily](https://tavily.com)
   - Create a free account (1,000 searches/month)

2. **Get API Key:**
   - Dashboard → API Keys
   - Copy your API key (starts with `tvly-dev-`)

---

#### 4.4 Azure Storage Account (Optional - for data upload)
<img width="1393" height="686" alt="image" src="https://github.com/user-attachments/assets/a7c0ced4-9653-41ba-a3ff-4d1b421f5b82" />

1. **Create Storage Account:**
   - Azure Portal → Create resource → Storage Account
   - Name:  Any available name for the storage account
   - Performance: Standard
   - Replication: LRS-Locally redundant storage (cheapest)

2. **Create Container:**
   - Go to Storage Account → Containers
   - Create new container: `nba-data`
   - Upload your CSV files to this container

3. **Get Connection String:**
   - Storage Account → Access Keys
   - Copy: **Connection string** from Key1
  
### Step 5: Configure Environment Variables

Create `.env` file in project root:
```env
# Azure Storage Config
AZURE_STORAGE_ACCOUNT_NAME = "your_storage_account_name"
AZURE_STORAGE_ACCOUNT_KEY = your_key_here

#Azure OpenAI Config
AZURE_OPENAI_API_KEY=your_key_here
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_DEPLOYMENT=your-deployment-name
AZURE_SEARCH_ENDPOINT=https://your-search.search.windows.net

# Qdrant Config
QDRANT_URL=your_qdrant_ cluster_url
QDRANT_API_KEY=your_qdrant_api_key

# LangChain Tavily
TAVILY_API_KEY=your_tavily_api_key
```
Important: Never commit `.env` to Git. It's already in `.gitignore`.
---

### Step 6: Verify Setup

Run the health check to ensure all connections work:
```bash
python app_health_check.py
```

### Step 7: Run the Application
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`
Note: You can change the Streamlit port number to 8080 or any other value. By using this command: 
```bash
streamlit run app.py --server.port=8080
```

## Screenshots
<img width="1438" height="769" alt="image" src="https://github.com/user-attachments/assets/e3e7cac2-dcb4-4860-904c-551ded567755" />
<img width="1438" height="769" alt="image" src="https://github.com/user-attachments/assets/6678f2bb-af00-4b64-9ab0-487ea549e5e8" />
<img width="1438" height="769" alt="image" src="https://github.com/user-attachments/assets/d3d580b7-58d5-469b-8304-27defab81047" />

Last Updated on: Monday, October 14, 2025

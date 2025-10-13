### Description 
AI-powered NBA statistics assistant using a hybrid RAG architecture with cross-validation and real-time web grounding

StatBot is a conversational AI assistant that answers natural language questions about NBA statistics, player performance, team records, and awards. Built with a sophisticated hybrid Retrieval-Augmented Generation (RAG) architecture, StatBot intelligently combines:

Historical database (2010-2025): 54,000+ curated documents from 13 NBA datasets
Real-time web search: Current 2025-26 season data and playoff information via Tavily API
Cross-validation: Automatically verifies facts across multiple sources for accuracy
Chain of Thought reasoning: Shows a step-by-step analytical process for transparency

data source: https://www.kaggle.com/datasets/sumitrodatta/nba-aba-baa-stats

### Connecting to Azure 
This project integrates with Azure Storage Account and Azure OpenAI Service using access key authentication. Access keys provide straightforward connection setup through connection strings, eliminating the need for Azure Active Directory configuration or token management—ideal for development and portfolio environments.
Security Best Practice: Access keys should be rotated every 30 days to maintain data security and integrity. Keys are stored in environment variables and excluded from version control via .gitignore. 

Access keys were chosen for simplicity in a portfolio demonstration context. They enable rapid development iteration without a complex identity infrastructure. However, production deployments should implement Managed Identity or Service Principal authentication to follow enterprise security standards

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

## Screenshots
<img width="1438" height="769" alt="image" src="https://github.com/user-attachments/assets/e3e7cac2-dcb4-4860-904c-551ded567755" />
<img width="1438" height="769" alt="image" src="https://github.com/user-attachments/assets/6678f2bb-af00-4b64-9ab0-487ea549e5e8" />
<img width="1438" height="769" alt="image" src="https://github.com/user-attachments/assets/d3d580b7-58d5-469b-8304-27defab81047" />

Last Updated on: Monday, October 13, 2025

### Description 
This is a chatbot for the NBA. Ask anything related to the NBA it will answer it 
This chatbot's data is limited to 1947 to 2025(July)

data source: https://www.kaggle.com/datasets/sumitrodatta/nba-aba-baa-stats

### Connecting to Azure 
This project connects with a Storage Account in Microsoft Azure. This connection is achieved using access keys, with a reminder to rotate keys every 30 days to retain the safety and integrity of the data. There are many different ways this connection can be achieved such as using a Service Principal or using a SAS token. Access keys provide the simplest setup for development and learning environments, working directly with connection strings without requiring additional Azure AD configuration or token management.

### Application Architecture 

<img width="7320" height="847" alt="Untitled diagram-2025-10-13-221059" src="https://github.com/user-attachments/assets/88633d5b-9309-4158-8d23-3c158cd2e40b" />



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




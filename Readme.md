### Description 
This is a chatbot for the NBA. Ask anything related to the NBA it will answer it 
This chatbot's data is limited to 1947 to 2025(July)

data source: https://www.kaggle.com/datasets/sumitrodatta/nba-aba-baa-stats

### Connecting to Azure 
This project connects with a Storage Account in Microsoft Azure. This connection is achieved using access keys, with a reminder to rotate keys every 30 days to retain the safety and integrity of the data. There are many different ways this connection can be achieved such as using a Service Principal or using a SAS token. Access keys provide the simplest setup for development and learning environments, working directly with connection strings without requiring additional Azure AD configuration or token management.

### Application Architecture  
<img width="1380" height="515" alt="image" src="https://github.com/user-attachments/assets/2138b59b-fcc9-42ea-8c02-3811cc8b6108" />




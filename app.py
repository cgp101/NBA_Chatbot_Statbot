import streamlit as st
import sys
import os
from langchain_pipeline import query_nba_chatbot

# Page config
st.set_page_config(
    page_title="NBA StatBot 🏀",
    page_icon="🏀",
    layout="centered"
)

st.title("🏀 NBA StatBot")
st.caption("Your AI-powered NBA statistics assistant | 2010-2025 + Current Season")

# Sidebar info
with st.sidebar:
    st.header("About")
    st.write("**Data Coverage:**")
    st.write("- 📊 Historical: 2010-2025 (15 seasons)")
    st.write("- 🌐 Current: 2025-26 season via web search")
    st.write("- 📁 13 NBA datasets, 54K+ documents")
    
    st.write("\n**Data Sources:**")
    st.write("- Historical data from [Kaggle NBA Stats (1947-present)](https://www.kaggle.com/datasets/sumitrodatta/nba-aba-baa-stats)")
    st.write("- Current season data via Tavily Search")
    
    st.write("\n**Powered by:**")
    st.write("- Azure OpenAI (GPT-4o-mini)")
    st.write("- Qdrant Cloud (vector database)")
    st.write("- Tavily Search API")
    st.write("- LangChain (RAG orchestration)")
    
    st.divider()
    st.caption("Built by Charit Gupta Paluri")
    st.caption("[GitHub](https://github.com/cgp101/NBA_Chatbot_Statbot)")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        
        # Show timing and sources for assistant messages
        if message["role"] == "assistant" and "metadata" in message:
            col1, col2 = st.columns([1, 3])
            with col1:
                st.caption(f"{message['metadata']['time']:.2f}s")
            with col2:
                if message['metadata']['urls']:
                    st.caption("** Sources:**")
                    for i, url in enumerate(message['metadata']['urls'], 1):
                        st.caption(f" [Source {i}]({url})")

# Chat input
if prompt := st.chat_input("Ask me anything about NBA stats or basketball..."):
    
    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Generate response
    with st.chat_message("assistant"):
        with st.spinner("Searching and thinking..."):
            response_data = query_nba_chatbot(prompt, top_k=5, enable_web_search=True)
        
        # Display answer
        st.markdown(response_data["answer"])
        
        # Display timing and sources
        col1, col2 = st.columns([1, 3])
        with col1:
            st.caption(f"{response_data['time']:.2f}s")
        with col2:
            if response_data['urls']:
                st.caption("**Web Sources:**")
                for i, url in enumerate(response_data['urls'], 1):
                    st.caption(f"[Source {i}]({url})")
    
    # Save to history with metadata
    st.session_state.messages.append({
        "role": "assistant",
        "content": response_data["answer"],
        "metadata": {
            "time": response_data["time"],
            "urls": response_data["urls"]
        }
    })
from openai import AzureOpenAI
import os
from dotenv import load_dotenv

load_dotenv()

# Azure OpenAI client setup
client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_KEY"),
    api_version="2024-12-01-preview",
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
)

def test_embeddings():
    print("\n Testing embeddings \n")
    try:
        response = client.embeddings.create(
            model=os.getenv("EMBEDDING_DEPLOYMENT_NAME"),
            input="Wemby is 2.26m tall"
        )
        embedding = response.data[0].embedding
        print("Test input: 'Wemby is 2.26m tall'")
        print(f"Embedding SUCCESS: {len(embedding)} dimensions")
        print(f"First 5 values: {embedding[:5]}")
        return True
    except Exception as e:
        print(f"Embedding FAILED: {e}")
        return False

def test_chat():
    print("\n Testing chat completion \n")
    try:
        response = client.chat.completions.create(
            model=os.getenv("CHAT_DEPLOYMENT_NAME"),
            messages=[
                {"role": "system", "content": "You are an NBA statistics assistant."},
                {"role": "user", "content": "Say 'NBA chatbot connected!' if you can read this."}
            ],
            max_completion_tokens=100
        )
        print(f"Finish reason: {response.choices[0].finish_reason}")
        answer = response.choices[0].message.content
        print(f"Chat SUCCESS: {answer}")
        return True
    except Exception as e:
        print(f"Chat FAILED: {e}")
        return False

if __name__ == "__main__":
    print("===Azure OpenAI Connection Test===")
    
    embedding_ok = test_embeddings()
    chat_ok = test_chat()
    
    if embedding_ok and chat_ok:
        print("Test Passed")
    else:
        print("Test Failed - Check your credentials")
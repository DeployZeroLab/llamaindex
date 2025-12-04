from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, Settings
from llama_index.llms.azure_openai import AzureOpenAI
from llama_index.embeddings.azure_openai import AzureOpenAIEmbedding
from dotenv import load_dotenv
import os
import time

load_dotenv()

Settings.llm = AzureOpenAI(
    model="gpt-4o",
    deployment_name="gpt-4o",
    api_key=os.getenv("OPENAI_API_KEY"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION")
)

Settings.embed_model = AzureOpenAIEmbedding(
    model="text-embedding-ada-002",
    deployment_name="text-embedding-ada-002",
    api_key=os.getenv("OPENAI_API_KEY"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
    embed_batch_size=1
)

# Create sample document if data folder is empty
if not os.path.exists("data") or not os.listdir("data"):
    os.makedirs("data", exist_ok=True)
    with open("data/sample.txt", "w") as f:
        f.write("LlamaIndex RAG System: This document demonstrates retrieval-augmented generation using Azure OpenAI for intelligent document querying.")

try:
    documents = SimpleDirectoryReader("data").load_data()
    print("Creating index... (this may take a moment due to rate limits)")
    time.sleep(2)  # Add delay before embedding
    index = VectorStoreIndex.from_documents(documents)
    query_engine = index.as_query_engine()
    
    response = query_engine.query("What is this about?")
    print(response)
except Exception as e:
    if "RateLimitError" in str(e) or "429" in str(e):
        print("Rate limit reached. Please wait 60 seconds and try again.")
        print("To avoid this, upgrade your Azure OpenAI pricing tier.")
    else:
        print(f"Error: {e}")

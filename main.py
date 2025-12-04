from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, Settings
from llama_index.core.node_parser import SentenceSplitter
from llama_index.core.prompts import PromptTemplate
from llama_index.llms.openai import OpenAI
from llama_index.embeddings.openai import OpenAIEmbedding
from dotenv import load_dotenv
import os
import time

load_dotenv()

Settings.llm = OpenAI(
    model="gpt-4o",
    api_key=os.getenv("OPENAI_API_KEY")
)

Settings.embed_model = OpenAIEmbedding(
    model="text-embedding-ada-002",
    api_key=os.getenv("OPENAI_API_KEY"),
    embed_batch_size=1
)

# Improved chunking strategy
Settings.node_parser = SentenceSplitter(
    chunk_size=256,
    chunk_overlap=20
)

# Custom prompt for better accuracy
qa_prompt = PromptTemplate(
    "Context: {context_str}\n"
    "Question: {query_str}\n"
    "Answer based ONLY on the provided context. If the answer isn't in the context, say 'Information not found in document'.\n"
    "Answer:"
)

def smart_query(question, query_engine, documents):
    """Handle both literal and semantic queries"""
    # Handle literal queries
    if any(word in question.lower() for word in ["first", "second", "third", "letter", "word", "character"]):
        full_text = documents[0].text
        if "second letter" in question.lower():
            return f"The second letter is '{full_text[1]}'"
        if "second word" in question.lower():
            words = full_text.split()
            return f"The second word is '{words[1]}'"
        if "first letter" in question.lower():
            return f"The first letter is '{full_text[0]}'"
        if "first word" in question.lower():
            words = full_text.split()
            return f"The first word is '{words[0]}'"
    
    # Use RAG for semantic queries
    return query_engine.query(question)

# Create sample document if data folder is empty
if not os.path.exists("data") or not os.listdir("data"):
    os.makedirs("data", exist_ok=True)
    with open("data/sample.txt", "w") as f:
        f.write("LlamaIndex RAG System: This document demonstrates retrieval-augmented generation using OpenAI for intelligent document querying. It allows users to ask questions about their documents and get AI-powered responses. The system uses vector embeddings to find relevant information and GPT models to generate answers.")

try:
    documents = SimpleDirectoryReader("data").load_data()
    print("Creating index... (this may take a moment due to rate limits)")
    time.sleep(2)  # Add delay before embedding
    index = VectorStoreIndex.from_documents(documents)
    
    # Improved query engine with better settings
    query_engine = index.as_query_engine(
        similarity_top_k=3,
        response_mode="tree_summarize"
    )
    
    # Update prompts for better accuracy
    query_engine.update_prompts({"response_synthesizer:text_qa_template": qa_prompt})
    
    print("\n🤖 RAG System Ready! Ask questions about your documents.")
    print("Type 'quit' or 'exit' to stop.\n")
    
    while True:
        question = input("❓ Your question: ").strip()
        
        if question.lower() in ['quit', 'exit', 'q']:
            print("Goodbye!")
            break
            
        if not question:
            continue
            
        try:
            response = smart_query(question, query_engine, documents)
            print(f"\n💡 Answer: {response}\n")
        except Exception as query_error:
            print(f"Error answering question: {query_error}\n")
            
except Exception as e:
    if "RateLimitError" in str(e) or "429" in str(e):
        print("Rate limit reached. Please wait 60 seconds and try again.")
        print("To avoid this, upgrade your OpenAI pricing tier.")
    else:
        print(f"Error: {e}")

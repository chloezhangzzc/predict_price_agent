"""
Build Vector Store Script

This script creates a Chroma vector database from the training dataset.
It encodes product descriptions using SentenceTransformer and stores them
for use in RAG-based price estimation.
"""

import os
from dotenv import load_dotenv
from huggingface_hub import login
import chromadb
from sentence_transformers import SentenceTransformer
from agents.items import Item
from tqdm import tqdm

load_dotenv(override=True)

DB = "products_vectorstore"
COLLECTION_NAME = "products"


def main():
    # Log in to HuggingFace
    hf_token = os.environ.get('HF_TOKEN')
    if hf_token:
        login(token=hf_token, add_to_git_credential=False)
        print("Logged in to HuggingFace")
    else:
        print("Warning: HF_TOKEN not found in environment variables")

    # Load dataset from HuggingFace Hub
    username = "ed-donner"
    dataset = f"{username}/items_full"
    
    print(f"Loading dataset from HuggingFace: {dataset}")
    train, val, test = Item.from_hub(dataset)
    print(f"Loaded {len(train):,} training items, {len(val):,} validation items, {len(test):,} test items")

    # Initialize Chroma client
    client = chromadb.PersistentClient(path=DB)
    
    # Check if collection exists
    existing_collection_names = [collection.name for collection in client.list_collections()]
    
    if COLLECTION_NAME not in existing_collection_names:
        print(f"Creating new collection: {COLLECTION_NAME}")
        collection = client.create_collection(COLLECTION_NAME)
        
        # Initialize encoder
        print("Loading SentenceTransformer encoder...")
        encoder = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
        
        # Process items in batches
        print("Encoding and storing vectors...")
        batch_size = 1000
        for i in tqdm(range(0, len(train), batch_size), desc="Processing batches"):
            batch_items = train[i:i + batch_size]
            documents = [item.summary for item in batch_items]
            vectors = encoder.encode(documents).astype(float).tolist()
            metadatas = [{"category": item.category, "price": item.price} for item in batch_items]
            ids = [f"doc_{j}" for j in range(i, i + len(batch_items))]
            
            collection.add(
                ids=ids,
                documents=documents,
                embeddings=vectors,
                metadatas=metadatas
            )
        
        print(f"Successfully created vector store with {len(train):,} items")
    else:
        print(f"Collection '{COLLECTION_NAME}' already exists. Skipping creation.")


if __name__ == "__main__":
    main()


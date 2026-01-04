"""
Test Agents Script

This script provides a way to test individual agents and the ensemble system.
Useful for debugging and validation before deploying.
"""

import os
import logging
from dotenv import load_dotenv
import chromadb
from agents.specialist_agent import SpecialistAgent
from agents.frontier_agent import FrontierAgent
from agents.ensemble_agent import EnsembleAgent
from agents.scanner_agent import ScannerAgent
from agents.messaging_agent import MessagingAgent

load_dotenv(override=True)

# Setup logging
logging.basicConfig(level=logging.INFO)
root = logging.getLogger()
root.setLevel(logging.INFO)


def test_specialist_agent():
    """Test the SpecialistAgent (fine-tuned LLM on Modal)"""
    print("\n=== Testing SpecialistAgent ===")
    agent = SpecialistAgent()
    result = agent.price("iPhone 15 Pro Max 256GB")
    print(f"Result: ${result:.2f}")


def test_frontier_agent(collection):
    """Test the FrontierAgent (RAG-based with GPT-5.1)"""
    print("\n=== Testing FrontierAgent ===")
    agent = FrontierAgent(collection)
    result = agent.price("Quadcast HyperX condenser mic, connects via usb-c to your computer for crystal clear audio")
    print(f"Result: ${result:.2f}")


def test_ensemble_agent(collection):
    """Test the EnsembleAgent (combines all models)"""
    print("\n=== Testing EnsembleAgent ===")
    agent = EnsembleAgent(collection)
    result = agent.price("Shure MV7+ professional podcaster microphone with usb-c and XLR outputs")
    print(f"Result: ${result:.2f}")


def test_scanner_agent():
    """Test the ScannerAgent (RSS feed scraping)"""
    print("\n=== Testing ScannerAgent ===")
    agent = ScannerAgent()
    result = agent.scan()
    if result:
        print(f"Found {len(result.deals)} deals")
        for deal in result.deals[:3]:
            print(f"  - {deal.product_description[:50]}... @ ${deal.price:.2f}")
    else:
        print("No deals found")


def main():
    print("Starting agent tests...")
    
    # Initialize Chroma collection
    DB = "products_vectorstore"
    client = chromadb.PersistentClient(path=DB)
    collection = client.get_or_create_collection("products")
    
    # Run tests
    try:
        test_specialist_agent()
    except Exception as e:
        print(f"Error testing SpecialistAgent: {e}")
    
    try:
        test_frontier_agent(collection)
    except Exception as e:
        print(f"Error testing FrontierAgent: {e}")
    
    try:
        test_ensemble_agent(collection)
    except Exception as e:
        print(f"Error testing EnsembleAgent: {e}")
    
    try:
        test_scanner_agent()
    except Exception as e:
        print(f"Error testing ScannerAgent: {e}")
    
    print("\n=== Testing complete ===")


if __name__ == "__main__":
    main()


#!/bin/bash

# Setup script for The Price is Right project

echo "Setting up The Price is Right project..."

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    echo "Creating .env file from template..."
    cp .env.example .env
    echo "Please edit .env file with your API keys and tokens"
fi

echo "Setup complete!"
echo ""
echo "Next steps:"
echo "1. Edit .env file with your API keys"
echo "2. Set up Modal: modal token set --token-id <id> --token-secret <secret>"
echo "3. Deploy Modal service: modal deploy modal_services/pricer_service.py"
echo "4. Build vector store: python scripts/build_vector_store.py"
echo "5. Run the app: python main.py"


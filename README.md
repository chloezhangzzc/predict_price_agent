# The Price is Right - Autonomous Deal Hunting Agentic AI

An autonomous agent framework that finds online deals by collaborating with a proprietary fine-tuned LLM deployed on Modal, and a RAG pipeline with a frontier model and Chroma vector database.

## Overview

This project implements a multi-agent system that:
- Scans RSS feeds for product deals
- Estimates true value using multiple AI models (fine-tuned LLM, RAG-based frontier model, neural network)
- Combines predictions using an ensemble approach
- Sends push notifications for deals with significant discounts

## Architecture

### Agents

1. **ScannerAgent**: Scrapes RSS feeds and identifies promising deals using GPT-5-mini
2. **SpecialistAgent**: Uses a fine-tuned Llama-3.2-3B model deployed on Modal
3. **FrontierAgent**: Employs RAG (Retrieval Augmented Generation) with GPT-5.1 and Chroma vector store
4. **NeuralNetworkAgent**: Uses a deep neural network trained on product data
5. **EnsembleAgent**: Combines predictions from all models with weighted averaging
6. **MessagingAgent**: Sends push notifications via Pushover for deals
7. **PlanningAgent**: Coordinates all agents to find and evaluate deals
8. **AutonomousPlanningAgent**: Uses OpenAI function calling for autonomous planning

### Core Components

- **DealAgentFramework**: Main orchestration framework
- **Vector Store**: Chroma database with 800k+ product embeddings
- **Modal Services**: Cloud-deployed fine-tuned LLM inference
- **Web UI**: Gradio-based interface for monitoring deals

## Setup

### Prerequisites

- Python 3.9+
- Modal.com account
- HuggingFace account with API token
- Pushover account (optional, for notifications)
- OpenAI API key

### Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd price_is_right_project
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
Create a `.env` file with:
```env
HF_TOKEN=your_huggingface_token
OPENAI_API_KEY=your_openai_key
MODAL_TOKEN_ID=your_modal_token_id
MODAL_TOKEN_SECRET=your_modal_token_secret
PUSHOVER_USER=your_pushover_user  # Optional
PUSHOVER_TOKEN=your_pushover_token  # Optional
PRICER_PREPROCESSOR_MODEL=ollama/llama3.2  # Optional, default model
```

4. Set up Modal:
```bash
modal token set --token-id <your-token-id> --token-secret <your-token-secret>
```

5. Set up Modal secrets:
- Go to https://modal.com/secrets
- Create a secret named `huggingface-secret` with key `HF_TOKEN` and your HuggingFace token as value

6. Deploy Modal services:
```bash
modal deploy modal_services/pricer_service.py
```

7. Build vector store:
```bash
python scripts/build_vector_store.py
```

## Usage

### Run the main application:
```bash
python main.py
```

This will launch a Gradio web interface where you can:
- Monitor deals being discovered
- View agent logs
- See vector store visualization
- Click on deals to receive push notifications

### Test individual agents:
```bash
python scripts/test_agents.py
```

### Run framework without UI:
```bash
python deal_agent_framework.py
```

## Project Structure

```
price_is_right_project/
├── agents/                  # Agent implementations
│   ├── agent.py            # Base agent class
│   ├── specialist_agent.py # Fine-tuned LLM agent
│   ├── frontier_agent.py   # RAG-based agent
│   ├── ensemble_agent.py   # Ensemble model
│   ├── scanner_agent.py    # RSS feed scanner
│   ├── messaging_agent.py  # Push notification agent
│   ├── planning_agent.py   # Planning coordinator
│   ├── autonomous_planning_agent.py  # Autonomous planner
│   ├── neural_network_agent.py      # Neural network agent
│   ├── deep_neural_network.py       # Neural network model
│   ├── preprocessor.py              # Text preprocessing
│   ├── evaluator.py                 # Evaluation utilities
│   ├── deals.py                     # Deal data models
│   └── items.py                     # Item data models
├── modal_services/         # Modal deployment files
│   ├── hello.py           # Hello world example
│   ├── llama.py           # Llama inference
│   └── pricer_service.py  # Fine-tuned pricer service
├── scripts/               # Utility scripts
│   ├── build_vector_store.py  # Create vector database
│   └── test_agents.py         # Test individual agents
├── utils/                 # Utility modules
│   └── log_utils.py       # Logging utilities
├── deal_agent_framework.py  # Main framework
├── main.py                # Main application entry point
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Key Features

### 1. Multi-Model Ensemble
Combines predictions from:
- Fine-tuned Llama-3.2-3B (10% weight)
- RAG-enhanced GPT-5.1 (80% weight)
- Deep Neural Network (10% weight)

### 2. RAG Pipeline
- Uses SentenceTransformer (all-MiniLM-L6-v2) for embeddings
- Chroma vector database with 800k+ products
- Retrieves top 5 similar products for context

### 3. Autonomous Planning
- Uses OpenAI function calling
- Automatically coordinates scanning, estimation, and notification
- Maintains memory of previously discovered deals

### 4. Real-time Monitoring
- Gradio web interface
- Live agent logs
- 3D visualization of vector store
- Deal table with pricing information

## Model Deployment

The fine-tuned model is deployed on Modal.com for scalable inference:
- Uses 4-bit quantization for efficiency
- Automatic scaling and caching
- GPU acceleration (T4)

To deploy:
```bash
modal deploy modal_services/pricer_service.py
```

## Configuration

### Changing Preprocessor Model
Edit `.env`:
```env
PRICER_PREPROCESSOR_MODEL=groq/openai/gpt-oss-20b
```

### Adjusting Ensemble Weights
Edit `agents/ensemble_agent.py`:
```python
combined = frontier * 0.8 + specialist * 0.1 + neural_network * 0.1
```

### Deal Threshold
Edit `agents/planning_agent.py`:
```python
DEAL_THRESHOLD = 50  # Minimum discount in dollars
```

## Data Sources

- Training data: HuggingFace dataset `ed-donner/items_full`
- RSS feeds: DealNews.com (Electronics, Computers, Smart Home)

## License

This project is for educational purposes.

## Contributing

Feel free to submit issues and enhancement requests!

## Acknowledgments

- Built as part of the LLM Engineering course
- Uses models and datasets from HuggingFace
- Deployed on Modal.com infrastructure


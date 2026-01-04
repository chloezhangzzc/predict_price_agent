# Quick Start Guide

This guide will help you get the Price is Right project up and running quickly.

## Prerequisites Checklist

Before starting, make sure you have:
- [ ] Python 3.9 or higher
- [ ] A HuggingFace account and API token
- [ ] An OpenAI API key
- [ ] A Modal.com account and credentials
- [ ] (Optional) Pushover account for notifications

## Step-by-Step Setup

### 1. Clone and Navigate
```bash
cd price_is_right_project
```

### 2. Set Up Environment
```bash
# Option A: Use the setup script
./setup.sh

# Option B: Manual setup
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure Environment Variables
```bash
cp .env.example .env
# Edit .env with your API keys and tokens
```

Required variables:
- `HF_TOKEN`: Your HuggingFace token (get it from https://huggingface.co/settings/tokens)
- `OPENAI_API_KEY`: Your OpenAI API key
- `MODAL_TOKEN_ID` and `MODAL_TOKEN_SECRET`: From Modal.com dashboard

Optional variables:
- `PUSHOVER_USER` and `PUSHOVER_TOKEN`: For push notifications
- `PRICER_PREPROCESSOR_MODEL`: Override default preprocessor model

### 4. Set Up Modal

#### 4.1 Authenticate with Modal
```bash
modal token set --token-id <your-token-id> --token-secret <your-token-secret>
```

#### 4.2 Create Modal Secret
1. Go to https://modal.com/secrets
2. Click "Create Secret"
3. Name it `huggingface-secret`
4. Add key `HF_TOKEN` with your HuggingFace token as value

#### 4.3 Deploy Pricer Service
```bash
modal deploy modal_services/pricer_service.py
```

Wait for deployment to complete (may take 5-10 minutes on first run).

### 5. Build Vector Database
```bash
python scripts/build_vector_store.py
```

This will:
- Download the dataset from HuggingFace
- Encode ~800k products using SentenceTransformer
- Store embeddings in Chroma vector database

**Note**: This takes 30+ minutes depending on your hardware. Be patient!

### 6. (Optional) Test Agents
```bash
python scripts/test_agents.py
```

This verifies that all agents are working correctly.

### 7. Run the Application
```bash
python main.py
```

The Gradio interface will open in your browser automatically.

## Troubleshooting

### Modal Authentication Issues
- Verify your Modal credentials in `.env`
- Check Modal dashboard at https://modal.com
- Try: `modal token new` then `modal token set...`

### HuggingFace Login Issues
- Verify `HF_TOKEN` in `.env`
- Try logging in manually: `huggingface-cli login`

### Vector Store Build Fails
- Check internet connection
- Verify `HF_TOKEN` is valid
- Try using the lite dataset: edit `build_vector_store.py` and change to `items_lite`

### Import Errors
- Make sure you're in the project root directory
- Verify all dependencies are installed: `pip install -r requirements.txt`
- Check that you're using the virtual environment

### Modal Service Not Responding
- Check deployment status: https://modal.com
- Verify the service name matches: `pricer-service`
- Try redeploying: `modal deploy modal_services/pricer_service.py`

## Next Steps

1. **Customize Deal Sources**: Edit `agents/deals.py` to add more RSS feeds
2. **Adjust Ensemble Weights**: Modify `agents/ensemble_agent.py` to change model weights
3. **Set Deal Threshold**: Change `DEAL_THRESHOLD` in `agents/planning_agent.py`
4. **Enable Notifications**: Set up Pushover and add credentials to `.env`

## Project Structure Reference

```
price_is_right_project/
├── agents/              # All agent implementations
├── modal_services/      # Cloud deployment files
├── scripts/            # Utility scripts
├── utils/              # Helper utilities
├── main.py             # Main application entry
├── deal_agent_framework.py  # Core framework
└── requirements.txt    # Dependencies
```

## Getting Help

- Check the main [README.md](README.md) for detailed documentation
- Review agent code in `agents/` directory
- Check logs in the Gradio interface for debugging

Happy deal hunting! 🎯


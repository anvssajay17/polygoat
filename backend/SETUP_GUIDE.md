# Backend Setup Guide

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

## Installation Steps

### 1. Navigate to Backend Directory

```bash
cd backend
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

**Windows:**
```bash
.\venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Create `.env` File

Create a `.env` file in the `backend` directory with the following content:

```env
# Environment Configuration
ENVIRONMENT=development
DEBUG=True

# API Configuration
API_V1_PREFIX=/api/v1

# CORS Configuration
# Add your frontend URLs separated by commas
CORS_ORIGINS=http://localhost:5173,http://localhost:3000,http://127.0.0.1:5173,http://127.0.0.1:3000

# Hugging Face Configuration
# Get your API key from: https://huggingface.co/settings/tokens
HUGGINGFACE_API_KEY=your_huggingface_api_key_here

# Hugging Face Model
# You can use any model from Hugging Face Model Hub
# Popular options:
# - meta-llama/Meta-Llama-3-8B-Instruct (default)
# - mistralai/Mistral-7B-Instruct-v0.2
# - google/flan-t5-xxl
# - microsoft/Phi-3-mini-4k-instruct
HUGGINGFACE_MODEL=meta-llama/Meta-Llama-3-8B-Instruct

# Logging Configuration
# Options: DEBUG, INFO, WARNING, ERROR, CRITICAL
LOG_LEVEL=INFO
```

### 6. Get Hugging Face API Key

1. Go to [Hugging Face](https://huggingface.co/)
2. Sign up or log in
3. Go to [Settings > Tokens](https://huggingface.co/settings/tokens)
4. Create a new token with "Read" permissions
5. Copy the token and paste it in your `.env` file as `HUGGINGFACE_API_KEY`

### 7. Run the Server

You can run the server in two ways:

**Option 1: Using Python (Recommended)**
```bash
python main.py
```

**Option 2: Using Uvicorn directly**
```bash
uvicorn main:app --reload
```

**Important:** Use `main:app` (not `app.main:app`) because `main.py` is at the root level, not inside the `app` folder.

The server will start on `http://localhost:8000` (or the port specified in your settings).

## Testing the API

Once the server is running, you can test it:

### Health Check
```bash
curl http://localhost:8000/health
```

### Test Pronouns Endpoint
```bash
curl -X POST http://localhost:8000/api/vocabulary/pronouns/ \
  -H "Content-Type: application/json" \
  -d '{"language": "Spanish"}'
```

## Troubleshooting

### API Key Issues
- Make sure your `HUGGINGFACE_API_KEY` is set correctly in the `.env` file
- Verify the API key is valid at [Hugging Face Settings](https://huggingface.co/settings/tokens)
- Check that the token has "Read" permissions

### Model Issues
- Some models may require special access or may be rate-limited
- If a model doesn't work, try a different one from the Hugging Face Model Hub
- Check the model's page on Hugging Face for any special requirements

### CORS Issues
- Make sure your frontend URL is included in `CORS_ORIGINS`
- If running on a different port, add it to the comma-separated list

### Timeout Issues
- The default timeout is 60 seconds
- If requests are timing out, the model might be slow or overloaded
- Try a different model or increase the timeout in `huggingface_service.py`

## Environment Variables Reference

| Variable | Description | Required | Default |
|----------|-------------|----------|---------|
| `ENVIRONMENT` | Environment name (development/production) | No | `development` |
| `DEBUG` | Enable debug mode | No | `True` |
| `CORS_ORIGINS` | Comma-separated list of allowed origins | No | `http://localhost:5173,...` |
| `HUGGINGFACE_API_KEY` | Your Hugging Face API token | **Yes** | - |
| `HUGGINGFACE_MODEL` | Model to use for inference | No | `meta-llama/Meta-Llama-3-8B-Instruct` |
| `LOG_LEVEL` | Logging level | No | `INFO` |


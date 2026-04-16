# Medical AI Chatbot API

AI-powered medical chatbot using Hugging Face Inference API.

## Setup

1. Clone the repository
2. Create virtual environment: `python -m venv venv`
3. Activate: `.\venv\Scripts\activate`
4. Install: `pip install -r requirements.txt`
5. Run: `uvicorn app.main:app --reload`
6. Open: http://localhost:8000/docs

## Docker

```bash
docker-compose up --build
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import chat
from app.config import settings

app = FastAPI(
    title="Medical AI Chatbot API",
    description="AI-powered medical chatbot using Hugging Face Inference API",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat.router)

@app.get("/")
async def root():
    return {
        "name": "Medical AI Chatbot API",
        "version": "1.0.0",
        "description": "AI-powered medical chatbot using Hugging Face",
        "documentation": "/docs",
        "health_check": "/api/v1/health",
        "endpoints": {
            "POST /api/v1/chat": "Send a medical question",
            "GET /api/v1/health": "Health check",
            "DELETE /api/v1/session/{session_id}": "Clear session history"
        }
    }

@app.on_event("startup")
async def startup_event():
    print("=" * 50)
    print("MEDICAL AI CHATBOT API - STARTING")
    print("=" * 50)
    print(f"Server: http://{settings.HOST}:{settings.PORT}")
    print(f"Documentation: http://{settings.HOST}:{settings.PORT}/docs")
    print(f"Model: {settings.MODEL_NAME}")
    api_status = "Yes" if settings.HUGGINGFACE_API_KEY and settings.HUGGINGFACE_API_KEY != "your_huggingface_api_key_here" else "No"
    print(f"API Key Configured: {api_status}")
    print("=" * 50)
    print("Ready to accept requests")
    print("=" * 50)

@app.on_event("shutdown")
async def shutdown_event():
    print("=" * 50)
    print("MEDICAL AI CHATBOT API - SHUTTING DOWN")
    print("=" * 50)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host=settings.HOST, port=settings.PORT, reload=True)
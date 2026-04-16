import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    """Application configuration settings"""
    
    def __init__(self):
        # Hugging Face API Configuration
        self.HUGGINGFACE_API_KEY: str = os.getenv("HUGGINGFACE_API_KEY", "")
        self.MODEL_NAME: str = os.getenv("MODEL_NAME", "microsoft/DialoGPT-medium")
        self.API_URL: str = os.getenv("API_URL", "https://api-inference.huggingface.co/models/microsoft/DialoGPT-medium")
        
        # Server Configuration
        self.HOST: str = os.getenv("HOST", "0.0.0.0")
        self.PORT: int = int(os.getenv("PORT", "8000"))
        
        # Medical System Prompt
        self.MEDICAL_SYSTEM_PROMPT: str = """You are a knowledgeable and compassionate medical assistant. 
Provide accurate, helpful, and safe medical information. Always include this disclaimer: 
'DISCLAIMER: This information is for educational purposes only. Please consult a healthcare professional for medical advice.'
If you don't know something, say so honestly. Never provide harmful or dangerous medical advice."""


settings = Settings()

if not settings.HUGGINGFACE_API_KEY or settings.HUGGINGFACE_API_KEY == "your_huggingface_api_key_here":
    print("=" * 50)
    print("WARNING: Hugging Face API key not found in .env file")
    print("Please add your API key to .env file")
    print("=" * 50)
else:
    print(f"Configuration loaded successfully. Model: {settings.MODEL_NAME}")
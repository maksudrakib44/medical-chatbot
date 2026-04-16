import httpx
from typing import List, Dict, Optional
from app.config import settings

class HuggingFaceService:
    def __init__(self):
        self.api_key = settings.HUGGINGFACE_API_KEY
        self.api_url = settings.API_URL
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        self.timeout = httpx.Timeout(60.0)
    
    async def generate_response(self, user_message: str, chat_history: Optional[List[Dict]] = None) -> str:
        try:
            if not self.api_key:
                return "ERROR: Hugging Face API key not configured"
            
            # Simple text generation payload
            payload = {
                "inputs": f"Question: {user_message}\nAnswer:",
                "parameters": {
                    "max_length": 200,
                    "temperature": 0.7,
                    "do_sample": True
                }
            }
            
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                response = await client.post(
                    self.api_url, 
                    headers=self.headers, 
                    json=payload
                )
                
                if response.status_code == 200:
                    result = response.json()
                    if isinstance(result, list) and len(result) > 0:
                        if "generated_text" in result[0]:
                            text = result[0]["generated_text"]
                            # Clean up the response
                            if "Answer:" in text:
                                text = text.split("Answer:")[-1].strip()
                            return f"{text}\n\nDISCLAIMER: For educational purposes only. Consult a healthcare professional."
                    return str(result)
                elif response.status_code == 401:
                    return "ERROR: Invalid API key. Please check your Hugging Face API key."
                elif response.status_code == 403:
                    return "ERROR: API key does not have access to this model."
                elif response.status_code == 404:
                    return "ERROR: Model not found. Please check the model name."
                elif response.status_code == 429:
                    return "Rate limit exceeded. Please wait a moment and try again."
                elif response.status_code == 503:
                    return "Model is loading. Please wait 10 seconds and try again."
                else:
                    return f"API Error {response.status_code}: {response.text[:100]}"
        except httpx.TimeoutException:
            return "Request timed out. The model is taking too long. Please try again."
        except Exception as e:
            return f"Error: {str(e)}"
    
    async def test_connection(self) -> bool:
        try:
            payload = {"inputs": "Test"}
            async with httpx.AsyncClient(timeout=httpx.Timeout(10.0)) as client:
                response = await client.post(self.api_url, headers=self.headers, json=payload)
                return response.status_code == 200
        except Exception:
            return False
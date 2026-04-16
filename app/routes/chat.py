from fastapi import APIRouter, HTTPException, status
from typing import Dict, List, Any
from app.models.schemas import ChatRequest, ChatResponse, HealthResponse
from app.services.huggingface import HuggingFaceService
from app.config import settings

router = APIRouter(prefix="/api/v1", tags=["medical-chatbot"])

hf_service = HuggingFaceService()
sessions: Dict[str, List[Dict[str, str]]] = {}


@router.post("/chat", response_model=ChatResponse, status_code=status.HTTP_200_OK)
async def chat(request: ChatRequest) -> ChatResponse:
    try:
        if request.session_id not in sessions:
            sessions[request.session_id] = []
        
        sessions[request.session_id].append({
            "role": "user",
            "content": request.message
        })
        
        ai_response = await hf_service.generate_response(
            user_message=request.message,
            chat_history=sessions[request.session_id]
        )
        
        sessions[request.session_id].append({
            "role": "assistant",
            "content": ai_response
        })
        
        if len(sessions[request.session_id]) > 20:
            sessions[request.session_id] = sessions[request.session_id][-20:]
        
        return ChatResponse(
            session_id=request.session_id,
            response=ai_response,
            model_used=settings.MODEL_NAME
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/health", response_model=HealthResponse)
async def health_check() -> HealthResponse:
    model_available = await hf_service.test_connection()
    return HealthResponse(
        status="healthy" if model_available else "degraded",
        model_available=model_available
    )


@router.delete("/session/{session_id}")
async def clear_session(session_id: str) -> Dict[str, Any]:
    if session_id in sessions:
        sessions[session_id] = []
        return {"status": "success", "message": f"Session {session_id} cleared"}
    raise HTTPException(status_code=404, detail="Session not found")


@router.get("/models")
async def get_model_info() -> Dict[str, Any]:
    return {
        "model_name": settings.MODEL_NAME,
        "api_configured": bool(settings.HUGGINGFACE_API_KEY and settings.HUGGINGFACE_API_KEY != "your_huggingface_api_key_here")
    }
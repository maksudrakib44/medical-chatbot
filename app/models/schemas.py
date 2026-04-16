from pydantic import BaseModel, Field
from datetime import datetime

class ChatRequest(BaseModel):
    session_id: str = Field(..., min_length=1, description="Unique session identifier")
    message: str = Field(..., min_length=1, max_length=2000, description="User's medical question")

class ChatResponse(BaseModel):
    session_id: str
    response: str
    model_used: str
    timestamp: datetime = Field(default_factory=datetime.now)

class HealthResponse(BaseModel):
    status: str
    model_available: bool
    timestamp: datetime = Field(default_factory=datetime.now)
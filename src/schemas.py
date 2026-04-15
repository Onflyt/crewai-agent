from pydantic import BaseModel
from typing import Optional, List


class ChatRequest(BaseModel):
    topic: str
    thread_id: Optional[str] = None


class ChatResponse(BaseModel):
    result: str
    thread_id: str


class HealthResponse(BaseModel):
    status: str
    model: str
    framework: str
    agents: List[str]

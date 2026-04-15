import os
import uuid
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .schemas import ChatRequest, ChatResponse, HealthResponse


threads = {}


@asynccontextmanager
async def lifespan(app: FastAPI):
    use_ollama = os.getenv("USE_OLLAMA", "").lower() in ("1", "true", "yes")
    if not use_ollama and not os.getenv("OPENAI_API_KEY"):
        print("WARNING: Set OPENAI_API_KEY or USE_OLLAMA=1")
    yield


app = FastAPI(
    title="Onflyt CrewAI Agent",
    description="Multi-agent crew powered by CrewAI framework",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", response_model=HealthResponse)
async def health():
    return HealthResponse(
        status="healthy",
        model=os.getenv("MODEL", "gpt-4o"),
        framework="crewai",
        agents=["researcher", "analyst", "writer", "editor"],
    )


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    from .crew import run_crew

    thread_id = request.thread_id or str(uuid.uuid4())

    try:
        result = run_crew(request.topic)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    threads[thread_id] = {"topic": request.topic, "result": result}

    return ChatResponse(result=result, thread_id=thread_id)


@app.get("/chat/{thread_id}")
async def get_result(thread_id: str):
    if thread_id not in threads:
        raise HTTPException(status_code=404, detail="Thread not found")
    return {"thread_id": thread_id, **threads[thread_id]}

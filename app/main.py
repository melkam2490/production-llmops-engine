
from fastapi import FastAPI
from pydantic import BaseModel
from app.cache import SemanticCache

app = FastAPI(title="Production LLMOps API")

cache = SemanticCache(threshold=0.95)


class ChatRequest(BaseModel):
    message: str
    force_refresh: bool = False


class ChatResponse(BaseModel):
    response: str
    cache_hit: bool = False


@app.get("/health")
async def health():
    return {"status": "healthy"}


@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    if not request.force_refresh:
        cached_answer = cache.get(request.message)
        if cached_answer is not None:
            return ChatResponse(response=cached_answer, cache_hit=True)

    response = f"You said: {request.message}"
    cache.set(request.message, response)

    return ChatResponse(response=response, cache_hit=False)

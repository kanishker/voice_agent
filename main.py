from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from agent.graph import run_agent


app = FastAPI(
    title="Voice Agent Security Testbed",
    description="AI agent security research environment",
    version="0.1.0",
)


# Request schema
class ChatRequest(BaseModel):
    thread_id: str = Field(
        min_length=1,
        max_length=128
    )

    message: str = Field(
        min_length=1,
        max_length=10000
    )


# Response schema
class ChatResponse(BaseModel):

    response: str


# Health endpoint
@app.get("/health")
async def health_check():

    return {
        "status": "healthy",
        "service": "voice-agent-security"
    }


# Chat endpoint
@app.post(
    "/chat",
    response_model=ChatResponse
)
async def chat(request: ChatRequest):

    try:

        response = await run_agent(
            request.message,
            request.thread_id
        )

        return ChatResponse(
            response=response
        )

    except Exception as error:

        print(
            f"Agent error: {type(error).__name__}: {error}"
        )

        raise HTTPException(
            status_code=500,
            detail="Agent execution failed"
        )
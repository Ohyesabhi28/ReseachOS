from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="ResearchOS API",
    description="A Multi-Agent Operating System for Autonomous Scientific Discovery",
    version="0.1.0"
)

class TopicRequest(BaseModel):
    topic: str

@app.get("/")
def read_root():
    return {"message": "Welcome to ResearchOS"}

@app.post("/research")
def start_research(request: TopicRequest):
    # This endpoint will eventually trigger the LangGraph workflow
    topic = request.topic
    if not topic:
        raise HTTPException(status_code=400, detail="Topic is required")
    
    # Placeholder for invoking the Planner Agent via LangGraph
    return {"status": "Research started", "topic": topic}

@app.get("/status/{topic_id}")
def get_status(topic_id: int):
    # Retrieve the state of the LangGraph or database entries for this topic
    return {"status": "In Progress", "topic_id": topic_id}

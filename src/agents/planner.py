from src.workflow.state import ResearchState
from langchain_google_genai import ChatGoogleGenerativeAI
import os

def planner_node(state: ResearchState) -> dict:
    topic = state.get("topic") or ""
    
    # Initialize the LLM (requires GEMINI_API_KEY in env)
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite", temperature=0.2)
    
    prompt = f"Create a high-level 5-step research plan for the following topic: {topic}"
    response = llm.invoke(prompt)
    
    # Parse list items roughly
    content = str(response.content)
    plan = [line.strip() for line in content.split("\n") if line.strip().startswith("-") or line.strip().startswith("*")]
    
    if not plan:
        plan = ["1. Literature Search", "2. Gap Analysis", "3. Experiment Design", "4. Execution", "5. Evaluation"]
        
    return {"plan": plan, "current_step": "planning_complete"}

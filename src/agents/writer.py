from src.workflow.state import ResearchState
from langchain_google_genai import ChatGoogleGenerativeAI

def writer_node(state: ResearchState) -> dict:
    topic = state.get("topic") or ""
    hypotheses = state.get("hypotheses") or []
    results = state.get("execution_results") or {}
    reflection = state.get("reflection") or ""
    
    hypothesis = hypotheses[0] if hypotheses else "N/A"
    
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite", temperature=0.3)
    
    prompt = f"""
    You are an expert scientific researcher. Write a research paper draft based on the following:
    
    Topic: {topic}
    Hypothesis Tested: {hypothesis}
    Execution Results STDOUT: {results.get('stdout', '')}
    Reflection & Conclusion: {reflection}
    
    Please write the draft in Markdown format with standard paper sections:
    - Title
    - Abstract
    - Introduction
    - Methodology
    - Results
    - Discussion
    - Conclusion
    """
    
    response = llm.invoke(prompt)
    paper_draft = str(response.content)
    
    return {"paper_draft": paper_draft, "current_step": "paper_written"}

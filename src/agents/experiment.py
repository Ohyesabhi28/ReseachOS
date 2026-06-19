from src.workflow.state import ResearchState
from langchain_google_genai import ChatGoogleGenerativeAI

def experiment_node(state: ResearchState) -> dict:
    topic = state.get("topic") or ""
    hypotheses = state.get("hypotheses") or []
    
    hypothesis = hypotheses[0] if hypotheses else "Default Hypothesis"
    
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite", temperature=0.2)
    
    prompt = f"""
    Topic: {topic}
    Hypothesis: {hypothesis}
    
    Task: Design an experiment to test this hypothesis.
    Provide the Python code using standard libraries (like sklearn, numpy) to run a simulation or experiment.
    Include print statements to output the final metrics.
    Return ONLY a valid Python code block.
    """
    
    response = llm.invoke(prompt)
    content = str(response.content)
    
    # Extract code block
    code = ""
    if "```python" in content:
        code = content.split("```python")[1].split("```")[0].strip()
    elif "```" in content:
        code = content.split("```")[1].split("```")[0].strip()
    else:
        code = content.strip()
        
    return {"code": code, "current_step": "experiment_designed"}

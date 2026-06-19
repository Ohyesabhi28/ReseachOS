from src.workflow.state import ResearchState
from langchain_google_genai import ChatGoogleGenerativeAI

def gap_hypothesis_node(state: ResearchState) -> dict:
    papers = state.get("papers") or []
    topic = state.get("topic") or ""
    
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite", temperature=0.7)
    
    paper_summaries = "\n".join([f"- {p['title']}: {p['abstract']}" for p in papers])
    
    prompt = f"""
    Topic: {topic}
    Recent Papers:
    {paper_summaries}
    
    Task:
    1. Identify 1 major research gap not covered by these papers.
    2. Propose 1 novel, testable hypothesis to address this gap.
    
    Format:
    GAP: [description]
    HYPOTHESIS: [description]
    """
    
    response = llm.invoke(prompt)
    content = str(response.content)
    
    gap = ""
    hypothesis = ""
    for line in content.split("\n"):
        if line.startswith("GAP:"):
            gap = line.replace("GAP:", "").strip()
        elif line.startswith("HYPOTHESIS:"):
            hypothesis = line.replace("HYPOTHESIS:", "").strip()
            
    return {"research_gaps": [gap], "hypotheses": [hypothesis], "current_step": "hypothesis_generated"}

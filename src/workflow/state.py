from typing import TypedDict, List, Dict, Any, Optional

class ResearchState(TypedDict):
    topic: str
    plan: Optional[List[str]]
    papers: Optional[List[Dict[str, Any]]]
    research_gaps: Optional[List[str]]
    hypotheses: Optional[List[str]]
    experiment_design: Optional[Dict[str, Any]]
    code: Optional[str]
    execution_results: Optional[Dict[str, Any]]
    reflection: Optional[str]
    paper_draft: Optional[str]
    current_step: str

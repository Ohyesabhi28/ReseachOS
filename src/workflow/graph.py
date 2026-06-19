from langgraph.graph import StateGraph, END
from src.workflow.state import ResearchState
from src.agents.planner import planner_node
from src.agents.literature import literature_node
from src.agents.gap_hypothesis import gap_hypothesis_node
from src.agents.experiment import experiment_node
from src.agents.evaluation_reflection import execution_reflection_node
from src.agents.writer import writer_node

def build_research_graph():
    workflow = StateGraph(ResearchState)
    
    # Add nodes
    workflow.add_node("planner", planner_node)
    workflow.add_node("literature", literature_node)
    workflow.add_node("gap_hypothesis", gap_hypothesis_node)
    workflow.add_node("experiment", experiment_node)
    workflow.add_node("evaluation", execution_reflection_node)
    workflow.add_node("writer", writer_node)
    
    # Add edges
    workflow.set_entry_point("planner")
    workflow.add_edge("planner", "literature")
    workflow.add_edge("literature", "gap_hypothesis")
    workflow.add_edge("gap_hypothesis", "experiment")
    workflow.add_edge("experiment", "evaluation")
    workflow.add_edge("evaluation", "writer")
    workflow.add_edge("writer", END)
    
    app = workflow.compile()
    return app

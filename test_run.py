import os
from dotenv import load_dotenv

# Load the .env file before anything else
load_dotenv()

from src.workflow.graph import build_research_graph

def main():
    print("Initializing ResearchOS Graph...")
    app = build_research_graph()
    
    initial_state = {
        "topic": "The impact of massive solar flares on low-earth orbit satellite navigation systems",
        "plan": [],
        "papers": [],
        "research_gaps": [],
        "hypotheses": [],
        "experiment_design": {},
        "code": "",
        "execution_results": {},
        "reflection": "",
        "paper_draft": "",
        "current_step": "init"
    }
    
    print("\n>>> Starting Autonomous Research on:")
    print(f"Topic: {initial_state['topic']}\n")
    print("-" * 50)
    
    # Stream the graph execution step-by-step
    for output in app.stream(initial_state):
        # LangGraph returns a dict with the node name as the key
        for node_name, state in output.items():
            print(f"[SUCCESS] Finished Agent: [{node_name}]")
            
            # Print brief snippets of what the agent produced
            if node_name == "planner":
                print(f"   Generated {len(state.get('plan', []))} plan steps.")
            elif node_name == "literature":
                print(f"   Found {len(state.get('papers', []))} papers.")
            elif node_name == "experiment":
                print(f"   Wrote code: {len(state.get('code', ''))} characters.")
            elif node_name == "evaluation":
                status = state.get('execution_results', {}).get('status', 'unknown')
                print(f"   Experiment Status: {status}")
            print("-" * 50)

    print("\n=== Research Complete! Here is the final Paper Draft ===\n")
    final_node = list(output.values())[0]
    print(final_node.get("paper_draft", "No draft generated."))

if __name__ == "__main__":
    main()

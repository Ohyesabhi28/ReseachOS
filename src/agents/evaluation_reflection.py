from src.workflow.state import ResearchState
from src.sandbox.executor import execute_code
from langchain_google_genai import ChatGoogleGenerativeAI

def execution_reflection_node(state: ResearchState) -> dict:
    code = state.get("code") or ""
    
    # Execute
    results = execute_code(code)
    
    # Reflect
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite", temperature=0.2)
    
    prompt = f"""
    We executed the following experiment code:
    ```python
    {code}
    ```
    
    Execution Results:
    Status: {results['status']}
    STDOUT: {results['stdout']}
    STDERR: {results['stderr']}
    
    Task: Reflect on these results. Are they successful? If failed, why? What is the conclusion?
    Provide a brief summary of the findings.
    """
    
    response = llm.invoke(prompt)
    reflection = str(response.content)
    
    return {
        "execution_results": results, 
        "reflection": reflection,
        "current_step": "evaluation_complete"
    }

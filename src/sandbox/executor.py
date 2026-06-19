import io
import re
import subprocess
from contextlib import redirect_stdout, redirect_stderr

def execute_code(code: str, retry_count: int = 0) -> dict:
    """
    Executes Python code in the current process with Auto-Healing capability.
    If a ModuleNotFoundError occurs, it attempts to install the missing library and retry.
    """
    stdout_capture = io.StringIO()
    stderr_capture = io.StringIO()
    
    result = {"status": "success", "stdout": "", "stderr": ""}
    
    try:
        with redirect_stdout(stdout_capture), redirect_stderr(stderr_capture):
            exec(code, {})
    except ModuleNotFoundError as e:
        if retry_count < 2:
            match = re.search(r"No module named '([^']+)'", str(e))
            if match:
                module_name = match.group(1)
                
                try:
                    # Attempt to install missing dependency using poetry
                    subprocess.run(
                        ["poetry", "add", module_name], 
                        check=True, 
                        capture_output=True
                    )
                    # Recursively retry the execution now that it's installed
                    return execute_code(code, retry_count + 1)
                except subprocess.CalledProcessError as install_err:
                    result["status"] = "failed"
                    result["stderr"] = f"Failed to auto-install {module_name}. Setup error: {install_err.stderr.decode()}"
            else:
                result["status"] = "failed"
                result["stderr"] = str(e)
        else:
            result["status"] = "failed"
            result["stderr"] = f"Auto-heal max retries exceeded. Error: {str(e)}"
    except Exception as e:
        result["status"] = "failed"
        result["stderr"] = str(e)
        
    result["stdout"] = stdout_capture.getvalue()
    if not result["stderr"]:
        result["stderr"] = stderr_capture.getvalue()
        
    return result

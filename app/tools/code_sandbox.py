import io
import time
from contextlib import redirect_stdout, redirect_stderr
from .base import ToolResult

def code_sandbox_tool(code: str) -> ToolResult:
    start_time = time.time()
    if not code:
        return ToolResult(
            success=False, output=None, error_code="MALFORMED_INPUT",
            error_message="Code snippet cannot be empty.", latency_ms=(time.time() - start_time)*1000
        )
        
    f_stdout = io.StringIO()
    f_stderr = io.StringIO()
    
    try:
        with redirect_stdout(f_stdout), redirect_stderr(f_stderr):
            exec(code, {"__builtins__": __builtins__}, {})
        
        stdout_str = f_stdout.getvalue()
        stderr_str = f_stderr.getvalue()
        
        output = {
            "stdout": stdout_str,
            "stderr": stderr_str,
            "exit_code": 1 if stderr_str else 0
        }
        
        return ToolResult(success=True, output=output, latency_ms=(time.time() - start_time)*1000)
    except Exception as e:
        return ToolResult(
            success=False, output={"stdout": f_stdout.getvalue(), "stderr": str(e), "exit_code": 1},
            error_code="EXECUTION_ERROR", error_message=str(e), latency_ms=(time.time() - start_time)*1000
        )

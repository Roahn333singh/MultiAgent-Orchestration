import time
from .base import ToolResult
from typing import List, Dict

def reflection_tool(context_history: List[Dict]) -> ToolResult:
    start_time = time.time()
    try:
        return ToolResult(success=True, output=context_history, latency_ms=(time.time() - start_time)*1000)
    except Exception as e:
        return ToolResult(
            success=False, output=None, error_code="REFLECTION_ERROR",
            error_message=str(e), latency_ms=(time.time() - start_time)*1000
        )

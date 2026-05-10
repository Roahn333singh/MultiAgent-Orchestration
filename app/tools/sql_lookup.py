import time
from .base import ToolResult

def sql_lookup_tool(sql_query: str) -> ToolResult:
    start_time = time.time()
    if not sql_query or not sql_query.lower().strip().startswith("select"):
        return ToolResult(
            success=False, output=None, error_code="MALFORMED_INPUT",
            error_message="Only SELECT queries are allowed.", latency_ms=(time.time() - start_time)*1000
        )
    
    try:
        results = [{"id": 1, "value": "test_data"}, {"id": 2, "value": "more_data"}]
        return ToolResult(success=True, output=results, latency_ms=(time.time() - start_time)*1000)
    except Exception as e:
        return ToolResult(
            success=False, output=None, error_code="TIMEOUT_ERROR",
            error_message="Database lookup timed out.", latency_ms=(time.time() - start_time)*1000
        )

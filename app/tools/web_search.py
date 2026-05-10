import time
from .base import ToolResult

def web_search_tool(query: str) -> ToolResult:
    start_time = time.time()
    try:
        if not query or len(query.strip()) == 0:
            return ToolResult(
                success=False, output=None, error_code="MALFORMED_INPUT", 
                error_message="Query cannot be empty.", latency_ms=(time.time() - start_time)*1000
            )
        
        results = [
            {"url": "https://example.com/1", "snippet": f"Result for {query}", "relevance_score": 0.9},
            {"url": "https://example.com/2", "snippet": "Another relevant result.", "relevance_score": 0.7}
        ]
        
        return ToolResult(
            success=True, output=results, latency_ms=(time.time() - start_time)*1000
        )
    except Exception as e:
        return ToolResult(
            success=False, output=None, error_code="INTERNAL_ERROR", 
            error_message=str(e), latency_ms=(time.time() - start_time)*1000
        )

from pydantic import BaseModel
from typing import Any, Optional

class ToolResult(BaseModel):
    success: bool
    output: Any
    error_code: Optional[str] = None
    error_message: Optional[str] = None
    latency_ms: float = 0.0

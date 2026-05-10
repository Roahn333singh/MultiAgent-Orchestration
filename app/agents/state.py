from typing import TypedDict, List, Dict, Any, Optional
import operator
from typing_extensions import Annotated

class TaskDependency(TypedDict):
    task_id: str
    description: str
    dependencies: List[str]
    status: str # "pending", "in_progress", "completed", "failed"
    result: Optional[str]

class AgentState(TypedDict):
    query: str
    context_budget: int
    context_used: int
    chat_history: Annotated[List[Dict[str, Any]], operator.add]
    tasks: Dict[str, TaskDependency]
    critique_flags: List[Dict[str, Any]]
    final_answer: str
    tool_calls: Annotated[List[Dict[str, Any]], operator.add]
    current_agent: str
    next_agent: str
    error_retries: int

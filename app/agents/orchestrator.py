from typing import Dict, Any
from .state import AgentState

def orchestrator_node(state: AgentState) -> Dict[str, Any]:
    """
    Dynamic routing logic. The Orchestrator decides the next step based on the state.
    """
    tasks = state.get("tasks", {})
    critiques = state.get("critique_flags", [])
    
    # 1. If no tasks, we need to decompose the query
    if not tasks:
        return {"next_agent": "decomposition"}
    
    # 2. Check for pending tasks whose dependencies are met
    pending_tasks = [t for t in tasks.values() if t["status"] == "pending"]
    if pending_tasks:
        for pt in pending_tasks:
            deps_met = all(tasks[dep]["status"] == "completed" for dep in pt["dependencies"])
            if deps_met:
                # Naive routing: if it sounds like a search task, use a tool. Else, use reasoning/RAG
                desc = pt["description"].lower()
                if "search" in desc or "run" in desc or "query" in desc:
                    return {"next_agent": "tool_execution"}
                return {"next_agent": "rag"}
    
    # 3. If all tasks are completed or failed, and no critique exists, go to critique
    in_progress_or_pending = [t for t in tasks.values() if t["status"] in ["pending", "in_progress"]]
    if not in_progress_or_pending and not critiques and not state.get("final_answer"):
        return {"next_agent": "critique"}
    
    # 4. If critiqued but no final answer, synthesize the final response
    if critiques and not state.get("final_answer"):
        return {"next_agent": "synthesis"}
        
    # 5. If final answer exists, we are done
    if state.get("final_answer"):
        return {"next_agent": "end"}
        
    return {"next_agent": "error_handler"}

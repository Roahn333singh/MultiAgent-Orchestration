import tiktoken
from typing import List, Dict, Any, Tuple

class ContextManager:
    def __init__(self, model_name: str = "gpt-4"):
        self.encoding = tiktoken.encoding_for_model(model_name)
    
    def count_tokens(self, text: str) -> int:
        if not text:
            return 0
        return len(self.encoding.encode(text))
    
    def check_budget(self, current_context: List[Dict[str, Any]], new_text: str, budget: int) -> Tuple[bool, int]:
        """
        Returns (is_under_budget, total_projected_tokens).
        """
        current_tokens = sum(self.count_tokens(str(msg.get("content", ""))) for msg in current_context)
        new_tokens = self.count_tokens(new_text)
        total = current_tokens + new_tokens
        return total <= budget, total

    def compress_context(self, context: List[Dict[str, Any]], budget: int) -> List[Dict[str, Any]]:
        """
        Compresses older conversational context if budget exceeded.
        Lossless for tool outputs and system instructions.
        Lossy for assistant/user conversational turns.
        """
        compressed = []
        current_tokens = 0
        
        for msg in reversed(context):
            msg_tokens = self.count_tokens(str(msg.get("content", "")))
            
            if msg.get("role") in ["system", "tool"]:
                compressed.insert(0, msg)
                current_tokens += msg_tokens
            else:
                if current_tokens + msg_tokens > budget:
                    summary = f"[Summarized context: {str(msg.get('content', ''))[:50]}...]"
                    summary_tokens = self.count_tokens(summary)
                    if current_tokens + summary_tokens <= budget:
                        compressed.insert(0, {"role": msg.get("role"), "content": summary})
                        current_tokens += summary_tokens
                else:
                    compressed.insert(0, msg)
                    current_tokens += msg_tokens
                    
        return compressed

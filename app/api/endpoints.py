from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import List, Dict, Any
import uuid

router = APIRouter()

class QueryRequest(BaseModel):
    query: str

class PromptApprovalRequest(BaseModel):
    rewrite_id: int
    approved: bool

@router.post("/chat/stream")
async def chat_stream(request: QueryRequest):
    """
    1. Submit a query and receive a streaming SSE response with real-time agent activity.
    """
    job_id = str(uuid.uuid4())
    return {"message": "Streaming endpoint stub", "job_id": job_id}

@router.get("/trace/{job_id}")
async def get_execution_trace(job_id: str):
    """
    2. Retrieve the full execution trace for a completed job by job ID.
    """
    return {"job_id": job_id, "trace": []}

@router.get("/eval/summary")
async def get_eval_summary():
    """
    3. Retrieve the latest eval run summary broken down by test category and scoring dimension.
    """
    return {"summary": "Eval summary stub"}

@router.post("/eval/prompt/approve")
async def approve_prompt_rewrite(request: PromptApprovalRequest):
    """
    4. Submit a human approval or rejection for a pending prompt rewrite.
    """
    return {"rewrite_id": request.rewrite_id, "status": "updated"}

@router.post("/eval/re-run")
async def trigger_reeval():
    """
    5. Trigger a targeted re-eval on previously failed cases using the latest approved prompts.
    """
    return {"message": "Re-evaluation started in background"}

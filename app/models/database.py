from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy import Column, Integer, String, DateTime, JSON, ForeignKey, Float
from datetime import datetime
from app.core.config import settings

engine = create_async_engine(settings.DATABASE_URL, echo=False)
AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
Base = declarative_base()

class JobRun(Base):
    __tablename__ = "job_runs"
    id = Column(String, primary_key=True)
    query = Column(String, nullable=False)
    status = Column(String, default="pending")
    created_at = Column(DateTime, default=datetime.utcnow)
    completed_at = Column(DateTime, nullable=True)

class AgentLog(Base):
    __tablename__ = "agent_logs"
    id = Column(Integer, primary_key=True, autoincrement=True)
    job_id = Column(String, ForeignKey("job_runs.id"))
    timestamp = Column(DateTime, default=datetime.utcnow)
    agent_id = Column(String, nullable=False)
    event_type = Column(String, nullable=False)
    input_hash = Column(String, nullable=True)
    output_hash = Column(String, nullable=True)
    latency_ms = Column(Float, nullable=True)
    token_count = Column(Integer, default=0)
    policy_violations = Column(JSON, nullable=True)

class EvalRun(Base):
    __tablename__ = "eval_runs"
    id = Column(Integer, primary_key=True, autoincrement=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
    test_category = Column(String, nullable=False)
    query = Column(String, nullable=False)
    score_correctness = Column(Float)
    score_citations = Column(Float)
    score_contradiction_resolution = Column(Float)
    score_tool_efficiency = Column(Float)
    score_context_compliance = Column(Float)
    score_critique_agreement = Column(Float)
    justification = Column(String)

class PromptRewrite(Base):
    __tablename__ = "prompt_rewrites"
    id = Column(Integer, primary_key=True, autoincrement=True)
    eval_run_id = Column(Integer, ForeignKey("eval_runs.id"))
    target_agent = Column(String, nullable=False)
    old_prompt = Column(String, nullable=False)
    new_prompt = Column(String, nullable=False)
    diff = Column(String, nullable=False)
    justification = Column(String, nullable=False)
    status = Column(String, default="pending_approval")
    created_at = Column(DateTime, default=datetime.utcnow)

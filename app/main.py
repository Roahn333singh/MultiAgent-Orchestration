from fastapi import FastAPI
from app.api.endpoints import router as api_router
from app.models.database import engine, Base

app = FastAPI(title="Mega AI Multi-Agent System")

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app.include_router(api_router, prefix="/api/v1")

@app.get("/health")
async def health_check():
    return {"status": "ok"}

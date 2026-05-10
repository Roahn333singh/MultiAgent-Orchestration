from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Mega AI"
    DATABASE_URL: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/mega_ai"
    OPENAI_API_KEY: str = ""

    class Config:
        env_file = ".env"

settings = Settings()

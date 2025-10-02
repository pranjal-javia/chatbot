from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    OLLAMA_API: str
    LANGSMITH_API_KEY: str
    LANGCHAIN_TRACING_V2: bool
    LANGSMITH_ENDPOINT: str
    LANGSMITH_PROJECT: str

    class Config:
        env_file = ".env"   # tells Pydantic to read from .env

settings = Settings()

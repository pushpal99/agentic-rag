from pydantic_settings import BaseSettings

# from app.config.settings import settings
# print(settings.GROQ_API_KEY)

class Settings(BaseSettings):

    OPENAI_API_KEY: str
    GROQ_API_KEY: str
    LANGSMITH_API_KEY: str
    DATABASE_URL: str
    QDRANT_URL: str

    class Config:
        env_file=".env"

settings = Settings()
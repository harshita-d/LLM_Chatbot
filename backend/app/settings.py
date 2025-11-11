from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    OPENAI_API_KEY: str | None = None
    LLM_MODE: str = "real"  # "fake" to avoid calling the LLM
    class Config:
        env_file = ".env"

settings = Settings()

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings."""

    ENV: str = "dev"
    DEBUG: bool = False
    SECRET_KEY: str = "your-secret-key"
    DATABASE_URL: str = "sqlite:///./test.db"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


def get_settings() -> Settings:
    """Get application settings."""
    return Settings()

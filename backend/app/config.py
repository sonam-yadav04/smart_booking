from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables or `.env`."""

    host_name: str = "Sonam Yadav"
    host_email: str = "you@gmail.com"
    host_timezone: str = "Asia/Kolkata"
    work_start: str = "10:00"
    work_end: str = "18:00"
    slot_minutes: int = 30

    database_url: str = "sqlite:///./bookings.db"

    google_client_secrets_file: str = "client_secret.json"
    google_token_file: str = "token.json"
    google_redirect_uri: str = "http://localhost:8000/auth/callback"

    groq_api_key: str = ""
    groq_model: str = "llama-3.3-70b-versatile"

    frontend_url: str = "http://localhost:3000"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    """Return a cached Settings instance."""
    return Settings()

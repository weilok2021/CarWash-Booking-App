from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """
    Application settings — read from environment variables (or .env file).

    Each field maps to an environment variable with the same name.
    For example, the field DATABASE_URL reads the DATABASE_URL env var.
    If the env var is missing, the default value is used.
    """

    # Database
    DATABASE_URL: str = "postgresql://carwash:carwash_dev_password@db:5432/carwash_db"

    # Security — used later for signing JWT tokens
    SECRET_KEY: str = "change-me-to-a-random-string"

    # CORS — which frontend URLs are allowed to call our API
    BACKEND_CORS_ORIGINS: str = "http://localhost:5173"

    model_config = {
        "env_file": ".env",
        "case_sensitive": True,
    }


# Create a single instance used throughout the entire app.
# Every file that needs config will do: from app.config import settings
settings = Settings()

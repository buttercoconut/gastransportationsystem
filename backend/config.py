"""Configuration settings for the backend.

Uses Pydantic's BaseSettings to load environment variables.  The defaults are
suitable for local development; in production you should override them via
`.env` or the environment.
"""

from pydantic import BaseSettings, Field

class Settings(BaseSettings):
    # Database
    DATABASE_URL: str = Field(
        default="sqlite:///./gas_transport.db",
        env="DATABASE_URL",
        description="SQLAlchemy database URL.",
    )

    # FastAPI
    API_PREFIX: str = Field(default="/api", env="API_PREFIX")

    # Logging
    LOG_LEVEL: str = Field(default="info", env="LOG_LEVEL")

    # Other settings can be added here

settings = Settings()

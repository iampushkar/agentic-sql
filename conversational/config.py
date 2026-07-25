"""Configuration module for the customer service agent."""

import os
import logging
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import AliasChoices, Field


logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

ENV_FILE_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "../.env"
)


class BaseConfig(BaseSettings):
    """Shared settings base that loads values from the project .env file."""

    model_config = SettingsConfigDict(
        env_file=ENV_FILE_PATH,
        case_sensitive=True,
        extra="ignore",
    )


class Config(BaseConfig):
    """Application settings loaded from the shared .env file."""

    app_name: str = "conversational"
    MODEL_NAME: str = Field(default="gemini-flash-latest")
    API_KEY: str | None = Field(
        default=None,
        validation_alias=AliasChoices("GOOGLE_API_KEY", "API_KEY"),
    )
    DB_HOST: str = Field(default="localhost")
    DB_PORT: int = Field(default=3306)
    DB_USER: str = Field(default="root")
    DB_PASSWORD: str = Field(default="")
    DB_NAME: str = Field(default="test_db")


config = Config()
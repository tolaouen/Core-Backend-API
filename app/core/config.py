from pydantic_settings import BaseSettings
from pydantic import Field, field_validator
from typing import List


class Settings(BaseSettings):
    PROJECT_NAME: str = "Hospital Control and Manage Status"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"

    BACKEND_CORS_ORIGINS: List[str] = Field(default=[], env="BACKEND_CORS_ORIGINS")

    SECRET_KEY: str = Field(..., env="SECRET_KEY")
    ALGORITHM: str = Field(default="HS256", env="ALGORITHM")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(
        default=60,
        env="ACCESS_TOKEN_EXPIRE_MINUTES"
    )

    DATABASE_URL: str = Field(..., env="DATABASE_URL")

    DEBUG: bool = Field(default=False, env="DEBUG")
    ENVIRONMENT: str = Field(default="development", env="ENVIRONMENT")

    @field_validator("BACKEND_CORS_ORIGINS", mode="before")
    @classmethod                                     
    def cors_origins(cls, v) -> List[str]:              
        if not v:
            return []
        if isinstance(v, list):
            return v
        return [i.strip() for i in v.split(",")]

    model_config = {
        "env_file": ".env",
        "case_sensitive": True,
        "extra": "ignore"
    }


settings = Settings()
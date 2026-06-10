from pydantic_settings import BaseSettings
from pydantic import Field, field_validator, model_validator
from typing import List, Optional
from urllib.parse import quote_plus


class Settings(BaseSettings):
    PROJECT_NAME: str = "API Provider"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"

    BACKEND_CORS_ORIGINS: List[str] = Field(default=[], env="BACKEND_CORS_ORIGINS")

    SECRET_KEY: str = Field(..., env="SECRET_KEY")
    ALGORITHM: str = Field(default="HS256", env="ALGORITHM")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(
        default=60,
        env="ACCESS_TOKEN_EXPIRE_MINUTES"
    )

    POSTGRES_USER: str = Field(..., env="POSTGRES_USER")
    POSTGRES_PASSWORD: str = Field(..., env="POSTGRES_PASSWORD")
    POSTGRES_DB: str = Field(..., env="POSTGRES_DB")
    HOST: str = Field(default="localhost", env="HOST")
    PORT: int = Field(default=5432, env="PORT")
    DATABASE_URL: Optional[str] = Field(..., env="DATABASE_URL")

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

    @model_validator(mode="after")
    @classmethod
    def assemble_database_url(cls, values):
        if values.DATABASE_URL:
            values.DATABASE_URL = values.DATABASE_URL.strip()
            if values.DATABASE_URL.startswith("postgres://"):
                values.DATABASE_URL = (
                    "postgresql://" + values.DATABASE_URL[len("postgres://"):]
                )
            return values

        password = quote_plus(values.POSTGRES_PASSWORD)
        values.DATABASE_URL = (
            f"postgresql://{values.POSTGRES_USER}:{password}"
            f"@{values.HOST}:{values.PORT}/{values.POSTGRES_DB}"
        )
        return values

    model_config = {
        "env_file": ".env",
        "case_sensitive": True,
        "extra": "ignore"
    }


settings = Settings()
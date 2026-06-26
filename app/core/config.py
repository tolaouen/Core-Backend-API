from pydantic_settings import BaseSettings
from pydantic import Field, field_validator, model_validator
from typing import List, Optional
from urllib.parse import quote_plus, parse_qsl, urlsplit, urlunsplit


class Settings(BaseSettings):
    PROJECT_NAME: str = "api development"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"

    BACKEND_CORS_ORIGINS: List[str] = Field(default=[], env="BACKEND_CORS_ORIGINS")

    SECRET_KEY: str = Field(..., env="SECRET_KEY")
    ALGORITHM: str = Field(default="HS256", env="ALGORITHM")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(
        default=60,
        env="ACCESS_TOKEN_EXPIRE_MINUTES"
    )

    POSTGRES_USER: Optional[str] = Field(default=None, env="POSTGRES_USER")
    POSTGRES_PASSWORD: Optional[str] = Field(default=None, env="POSTGRES_PASSWORD")
    POSTGRES_DB: Optional[str] = Field(default=None, env="POSTGRES_DB")
    HOST: str = Field(default="localhost", env="HOST")
    PORT: int = Field(default=5432, env="PORT")
    DATABASE_URL: Optional[str] = Field(default=None, env="DATABASE_URL")

    DEBUG: bool = Field(default=False, env="DEBUG")
    ENVIRONMENT: Optional[str] = Field(default=None, env="ENVIRONMENT")

    @field_validator("BACKEND_CORS_ORIGINS", mode="before")
    @classmethod                                     
    def cors_origins(cls, v) -> List[str]:              
        if not v:
            return []
        if isinstance(v, list):
            return v
        return [i.strip() for i in v.split(",")]

    def _sanitize_database_url(self, database_url: str) -> str:
        parsed = urlsplit(database_url.strip())
        if not parsed.query:
            return database_url.strip()

        filtered_query = [
            (key, value)
            for key, value in parse_qsl(parsed.query, keep_blank_values=True)
            if key.lower() != "pgbouncer"
        ]
        query = "&".join(f"{key}={value}" for key, value in filtered_query)

        return urlunsplit((parsed.scheme, parsed.netloc, parsed.path, query, parsed.fragment))

    @model_validator(mode="after")
    def assemble_database_url(self):
        if self.DATABASE_URL:
            self.DATABASE_URL = self._sanitize_database_url(self.DATABASE_URL)
            if self.DATABASE_URL.startswith("postgres://"):
                self.DATABASE_URL = (
                    "postgresql://" + self.DATABASE_URL[len("postgres://"):]
                )
            return self

        if not (self.POSTGRES_USER and self.POSTGRES_PASSWORD and self.POSTGRES_DB):
            raise ValueError(
                "Either DATABASE_URL or POSTGRES_USER, POSTGRES_PASSWORD and POSTGRES_DB must be set."
            )

        password = quote_plus(self.POSTGRES_PASSWORD)
        self.DATABASE_URL = (
            f"postgresql://{self.POSTGRES_USER}:{password}"
            f"@{self.HOST}:{self.PORT}/{self.POSTGRES_DB}"
        )
        return self

    model_config = {
        "env_file": ".env",
        "case_sensitive": True,
        "extra": "ignore"
    }


settings = Settings()
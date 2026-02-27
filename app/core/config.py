from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    PROJECT_NAME: str = "Student Management System"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"

    SECRET_KEY: str = Field(..., env="SECRET_KEY")
    ALGORITHM: str = Field(..., env="ALGORITHM")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(defalt=0, env="ACCESS_TOKEN_EXPIRE_MINUTEs")

    DATABASE_URL: str = Field(..., env="DATABASE_URL")

    model_config = {
        "env_file":".env",
        "case_sensitive": True
    }

settings = Settings()
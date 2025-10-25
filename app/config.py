from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql://postgres:letmein@localhost:5432/hiv_dr"
    PROJECT_NAME: str = "HIV DR Application API"
    API_V1_STR: str = "/api/v1"
    SECRET_KEY: str = "supersecretkey1234567890" 
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    class Config:
        env_file = ".env"

settings = Settings()

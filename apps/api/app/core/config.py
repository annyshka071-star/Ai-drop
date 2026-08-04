from pydantic_settings import BaseSettings
class Settings(BaseSettings):
    app_name: str = "AiDrop Commerce API"
    database_url: str = "postgresql+asyncpg://aidrop:aidrop@postgres:5432/aidrop"
    redis_url: str = "redis://redis:6379/0"
    jwt_secret: str
    jwt_algorithm: str = "HS256"
    cors_origins: list[str] = ["http://localhost:3000"]
settings = Settings()

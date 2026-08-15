from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # OPENAI_API_KEY: str

    # QDRANT_URL: str
    # QDRANT_API_KEY: str

    JWT_SECRET_KEY: str = "bjbsdkjc2383"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()
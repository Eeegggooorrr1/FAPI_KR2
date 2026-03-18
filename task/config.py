from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    SECRET_KEY: str
    SESSION_TTL: int = 300
    RENEW_TIME: int = 180

    model_config = SettingsConfigDict(env_file=Path(__file__).parent.parent / ".env")


settings = Settings()

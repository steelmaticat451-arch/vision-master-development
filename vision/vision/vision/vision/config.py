import os
from pydantic_settings import BaseSettings, SettingsConfigDict


class VisionSettings(BaseSettings):
    app_name: str = "Vision AI"
    environment: str = "development"
    api_version: str = "v1"
    debug: bool = False

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = VisionSettings()

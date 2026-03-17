from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "AI Research Analyst"
    app_env: str = "development"
    app_host: str = "0.0.0.0"
    app_port: int = 8000
    report_output_dir: Path = Path("reports/generated")
    default_collection_name: str = "market-scan"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")


settings = Settings()

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    # Database
    database_url: str = "postgresql+asyncpg://ski:ski@localhost:5432/ski_assistant"
    db_echo: bool = False

    # AI
    anthropic_api_key: str
    llm_model: str = "claude-opus-4-6"

    # App
    debug: bool = False
    secret_key: str  # used for JWT signing

    # CORS
    allowed_origins: list[str] = ["http://localhost:3000"]


settings = Settings()  # type: ignore[call-arg]

from pathlib import Path
from typing import Annotated

from pydantic import SecretStr, field_validator
from pydantic_settings import BaseSettings, NoDecode, SettingsConfigDict

BACKEND_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=BACKEND_DIR / ".env",
        extra="ignore",
        # Validation errors echo their input by default, which would put secrets in the logs.
        hide_input_in_errors=True,
    )

    supabase_url: str
    supabase_anon_key: str
    supabase_service_role_key: SecretStr

    # Direct/session connection, not the transaction pooler: Alembic needs a session.
    database_url: SecretStr

    openai_api_key: SecretStr
    openai_embedding_model: str = "text-embedding-3-small"
    # Must match the vector(1536) column on document_chunks.
    openai_embedding_dimensions: int = 1536

    # NoDecode: the env var is comma-separated, not the JSON pydantic-settings expects for lists.
    allowed_origins: Annotated[list[str], NoDecode]

    @field_validator("allowed_origins", mode="before")
    @classmethod
    def split_origins(cls, value: object) -> object:
        if isinstance(value, str):
            return [origin.strip() for origin in value.split(",") if origin.strip()]
        return value


settings = Settings()

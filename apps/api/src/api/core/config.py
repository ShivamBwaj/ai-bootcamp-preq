from pydantic_settings import BaseSettings, SettingsConfigDict


class Config(BaseSettings):
    GROQ_API_KEY: str
    GEMINI_API_KEY: str | None = None
    GOOGLE_API_KEY: str | None = None

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    @property
    def gemini_api_key(self) -> str:
        return self.GEMINI_API_KEY or self.GOOGLE_API_KEY or ""


config = Config()

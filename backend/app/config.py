from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Bright English"
    secret_key: str = "development-only-change-me"
    database_url: str = "sqlite:///./english_tutor.db"
    frontend_origin: str = "http://127.0.0.1:5500"
    gemini_api_key: str = ""
    gemini_model: str = "gemini-1.5-flash"
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()

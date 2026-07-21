from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    monday_api_token: str = "eyJhbGciOiJIUzI1NiJ9.eyJ0aWQiOjY4NDg2NzYwMCwiYWFpIjoxMSwidWlkIjoxMTA0NjYyOTIsImlhZCI6IjIwMjYtMDctMjFUMDk6MDQ6MDkuMDAwWiIsInBlciI6Im1lOndyaXRlIiwiYWN0aWQiOjM2MTMwOTQ0LCJyZ24iOiJhcHNlMiJ9.olHrnCc-OqYr42Frnn-LvQiiDnWRKMnQXq1DpmCH5jQ"
    deals_board_id: int = 5030094589
    work_order_board_id: int = 5030093951
    gemini_api_key: str = ""
    gemini_model: str = "gemini-3.5-flash"
    frontend_origins: str = "http://localhost:5173,http://127.0.0.1:5173"
    monday_cache_seconds: int = 60

    @property
    def cors_origins(self) -> list[str]:
        return [origin.strip() for origin in self.frontend_origins.split(",") if origin.strip()]


@lru_cache
@lru_cache
def get_settings() -> Settings:
    settings = Settings()

    print("=" * 60)
    print("MONDAY TOKEN :", bool(settings.monday_api_token))
    print("GEMINI KEY   :", repr(settings.gemini_api_key))
    print("MODEL        :", settings.gemini_model)
    print("=" * 60)

    return settings

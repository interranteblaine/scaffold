from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "clock_blockers_local"
    log_level: str = "INFO"


settings = Settings()  # loads from env if present

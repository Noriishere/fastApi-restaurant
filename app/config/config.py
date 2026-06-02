from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    APP_NAME: str
    APP_ENV: str

    DB_HOST: str
    DB_PORT: int
    DB_PASSWORD: str
    DB_DATABASE: str
    DB_USERNAME: str

    model_config = SettingsConfigDict(
        env_file=".env"
    )

settings = Settings()
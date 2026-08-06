from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str
    APP_ENV: str

    DB_HOST: str
    DB_PORT: int
    DB_PASSWORD: str
    DB_DATABASE: str
    DB_USERNAME: str

    SECRET_KEY: str = "super-secret-key-norrestaurant-api-change-me"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()
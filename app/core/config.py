from dotenv import load_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict

load_dotenv()


class Settings(BaseSettings):
    PROJECT_NAME: str

    DATABASE_URL: str

    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int

    # PAYSTACK - TEMPORARILY OPTIONAL
    PAYSTACK_PUBLIC_KEY: str | None = None
    PAYSTACK_SECRET_KEY: str | None = None

    # EMAIL - TEMPORARILY OPTIONAL
    EMAIL_ADDRESS: str | None = None
    EMAIL_PASSWORD: str | None = None

    # AMADEUS
    AMADEUS_API_KEY: str = ""
    AMADEUS_API_SECRET: str = ""

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )


settings = Settings()
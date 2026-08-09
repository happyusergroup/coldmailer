from pathlib import Path
import os

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[3]
ENV_FILE = BASE_DIR / ".env"

load_dotenv(ENV_FILE, override=True)


class Settings:
    def __init__(self):
        self.DOMAIN = os.getenv("DOMAIN")

        self.POSTGRES_DB = os.getenv("POSTGRES_DB")
        self.POSTGRES_USER = os.getenv("POSTGRES_USER")
        self.POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD")

        self.SECRET_KEY = os.getenv("SECRET_KEY")
        self.ENCRYPTION_KEY = os.getenv("ENCRYPTION_KEY")

        self.DATABASE_URL = (
            f"postgresql://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}"
            f"@localhost:5432/{self.POSTGRES_DB}"
        )


settings = Settings()

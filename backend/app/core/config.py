import os
from functools import cached_property
from pathlib import Path

from dotenv import load_dotenv


load_dotenv()


class Settings:
    def __init__(self) -> None:
        self.backend_cors_origins = os.getenv(
            "BACKEND_CORS_ORIGINS",
            "http://localhost:3000,http://127.0.0.1:3000",
        )

    @cached_property
    def backend_dir(self) -> Path:
        return Path(__file__).resolve().parents[2]

    @cached_property
    def data_dir(self) -> Path:
        return self.backend_dir / "data"

    @property
    def cors_origins(self) -> list[str]:
        return [origin.strip() for origin in self.backend_cors_origins.split(",") if origin.strip()]


settings = Settings()

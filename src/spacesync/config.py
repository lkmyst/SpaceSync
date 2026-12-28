import os
from pathlib import Path

from sqlalchemy.engine import URL

PROJECT_ROOT = Path(__file__).resolve().parents[2]


class BaseConfig:
    SECRET_KEY: str
    TESTING = False
    DATABASE_PATH: Path
    DATABASE_URL: URL

    @classmethod
    def from_environment(cls) -> dict:
        return {}


class DevelopmentConfig(BaseConfig):
    SECRET_KEY = "dev-secret-key"
    TESTING = False

    DATABASE_PATH = PROJECT_ROOT / "instance"
    DATABASE_URL = URL.create(
        "sqlite",
        database=str(DATABASE_PATH / "spacesync_dev.db"),
    )


class ProductionConfig(BaseConfig):
    TESTING = False

    # SECRET_KEY and DATABASE_PATH must be provided by the deployment environment
    # and are loaded by create_app()
    @classmethod
    def from_environment(cls) -> dict:
        database_path = Path(os.environ["DATABASE_PATH"])
        return {
            "SECRET_KEY": os.environ["SECRET_KEY"],
            "DATABASE_PATH": database_path,
            "DATABASE_URL": URL.create(
                "sqlite",
                database=str(database_path / "spacesync.db"),
            ),
        }

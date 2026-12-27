import os
from pathlib import Path

from flask import Flask
from sqlalchemy.engine import URL

from spacesync.authentication import authentication_bp
from spacesync.config import (
    AppConfig,
    DevelopmentConfig,
    ProductionConfig,
    TestingConfig,
)
from spacesync.database import create_database_engine, create_session_factory

PROJECT_ROOT = Path(__file__).resolve().parents[2]
INSTANCE_PATH = PROJECT_ROOT / "instance"
TESTING_PATH = PROJECT_ROOT / ".pytest_tmp"


def create_app(config_class:type[AppConfig]) -> Flask:
    app = Flask(
        __name__,
        instance_path=str(INSTANCE_PATH),
        instance_relative_config=True
    )

    app.config.from_object(config_class)

    if config_class is DevelopmentConfig:
        INSTANCE_PATH.mkdir(parents=True, exist_ok=True)
        database_url = URL.create(
            "sqlite",
            database=str(INSTANCE_PATH / "spacesync.db"),
        )
    elif config_class is TestingConfig:
        TESTING_PATH.mkdir(parents=True, exist_ok=True)
        database_url = URL.create(
            "sqlite",
            database=str(TESTING_PATH / "test.db")
        )
    elif config_class is ProductionConfig:
        database_url = URL.create(
            "sqlite",
            database=str(os.environ["DATABASE_PATH"])   # TODO: Not implemented
        )
    else:
        raise ValueError(f"Unsupported config class: {config_class}")

    database_engine = create_database_engine(database_url)
    database_session_factory = create_session_factory(database_engine)

    app.extensions["spacesync_database_engine"] = database_engine
    app.extensions["spacesync_database_session_factory"] = database_session_factory

    app.register_blueprint(authentication_bp)

    return app

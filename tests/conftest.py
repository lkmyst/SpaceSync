from collections.abc import Generator
from pathlib import Path

import pytest
from flask import Flask
from sqlalchemy.engine import URL

from spacesync import create_app
from spacesync.config import BaseConfig


@pytest.fixture
def app(tmp_path: Path) -> Generator[Flask]:
    class TestingConfig(BaseConfig):
        SECRET_KEY = "test-secret-key"
        TESTING = True

        DATABASE_PATH = tmp_path
        DATABASE_URL = URL.create(
            "sqlite",
            database=str(DATABASE_PATH / "test.db"),
        )

    app = create_app(TestingConfig)

    try:
        yield app
    finally:
        app.extensions["spacesync_database_engine"].dispose()

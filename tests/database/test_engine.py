from pathlib import Path

import pytest
from sqlalchemy import URL
from sqlalchemy.engine import Engine
from sqlalchemy.exc import IntegrityError

from spacesync.database import create_database_engine


def test_create_database_engine(tmp_path: Path) -> None:
    database_url = URL.create(
        "sqlite",
        database=str(tmp_path / "test.db"),
    )
    engine = create_database_engine(database_url)

    try:
        assert isinstance(engine, Engine)
        assert engine.url == database_url
    finally:
        engine.dispose()


def test_sqlite_foreign_key_constraint_enabled(engine: Engine) -> None:
    with engine.connect() as connection:
        foreign_keys = connection.exec_driver_sql(
            "PRAGMA foreign_keys;"
        ).scalar_one()
        assert foreign_keys == 1


def test_sqlite_foreign_key_constraint_enforcement(engine: Engine) -> None:
    with engine.begin() as connection:
        connection.exec_driver_sql(
            "CREATE TABLE parent ("
            "   id INTEGER PRIMARY KEY"
            ");"
        )
        connection.exec_driver_sql(
            "CREATE TABLE child ("
            "   id INTEGER PRIMARY KEY,"
            "   parent_id INTEGER NOT NULL REFERENCES parent(id)"
            ");"
        )

    with pytest.raises(IntegrityError, match="FOREIGN KEY constraint failed"):
        with engine.begin() as connection:
            connection.exec_driver_sql(
                "INSERT INTO child (id, parent_id)"
                "   VALUES (1, 2);"
            )

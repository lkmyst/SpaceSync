from sqlite3 import Connection

from sqlalchemy import URL, create_engine, event
from sqlalchemy.engine import Engine
from sqlalchemy.pool import ConnectionPoolEntry


def create_database_engine(database_url: str | URL) -> Engine:
    engine = create_engine(database_url)

    if engine.dialect.name == "sqlite":

        @event.listens_for(engine, "connect")
        def enable_sqlite_foreign_keys(
            dbapi_connection: Connection,
            connection_record: ConnectionPoolEntry,
        ) -> None:
            autocommit = dbapi_connection.autocommit
            dbapi_connection.autocommit = True

            try:
                cursor = dbapi_connection.cursor()
                try:
                    cursor.execute("PRAGMA foreign_keys=ON")
                finally:
                    cursor.close()
            finally:
                dbapi_connection.autocommit = autocommit

    return engine

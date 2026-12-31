from pathlib import Path

from flask import Flask

from spacesync.authentication import authentication_bp
from spacesync.config import PROJECT_ROOT, BaseConfig
from spacesync.database import create_database_engine, create_session_factory
from spacesync.database.base import Base

INSTANCE_PATH = PROJECT_ROOT / "instance"


def create_app(config_class: type[BaseConfig]) -> Flask:
    app = Flask(
        __name__,
        instance_path=str(INSTANCE_PATH),
        instance_relative_config=True
    )

    app.config.from_object(config_class)
    app.config.update(config_class.from_environment())

    Path(app.config["DATABASE_PATH"]).mkdir(parents=True, exist_ok=True)

    database_engine = create_database_engine(app.config["DATABASE_URL"])
    database_session_factory = create_session_factory(database_engine)

    app.extensions["spacesync_database_engine"] = database_engine
    app.extensions["spacesync_database_session_factory"] = database_session_factory

    Base.metadata.create_all(database_engine)

    app.register_blueprint(authentication_bp)

    return app

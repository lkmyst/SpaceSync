from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session, sessionmaker

from spacesync.database import create_session_factory


def test_create_session_factory(engine: Engine) -> None:
    session_factory = create_session_factory(engine)

    assert isinstance(session_factory, sessionmaker)

    with session_factory() as session:
        assert isinstance(session, Session)
        assert session.get_bind() is engine

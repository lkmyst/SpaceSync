import pytest
from flask import Flask
from sqlalchemy.orm import Session, sessionmaker
from werkzeug.security import generate_password_hash

from spacesync.models import User
from spacesync.models.enums import UserType


@pytest.fixture
def authentication_app(app: Flask) -> Flask:
    database_session_factory: sessionmaker[Session] = app.extensions[
        "spacesync_database_session_factory"
    ]

    users = [
        User(
            user_id=0,
            login_id="system",
            password_hash=None,
            display_name="System",
            user_type=UserType.SYSTEM,
            is_admin=False,
        ),
        User(
            user_id=1,
            login_id="test_student_01",
            password_hash=generate_password_hash("student-01-password"),
            display_name="Test_Student_01",
            user_type=UserType.STUDENT,
            is_admin=False,
        ),
        User(
            user_id=2,
            login_id="test_staff_01",
            password_hash=generate_password_hash("staff-01-password"),
            display_name="Test_Staff_01",
            user_type=UserType.STAFF,
            is_admin=False,
        ),
    ]

    with database_session_factory() as database_session:
        database_session.add_all(users)
        database_session.commit()

    return app


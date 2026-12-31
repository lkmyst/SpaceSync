from flask import Flask


# AUTH-01
def test_login_student_success(authentication_app: Flask) -> None:
    client = authentication_app.test_client()

    response = client.post(
        "/login",
        json={
            "login_id": "test_student_01",
            "password": "student-01-password",
        },
    )

    assert response.status_code == 200
    assert response.json == {"message": "Login successful"}

    with client.session_transaction() as flask_session:
        assert flask_session["user_id"] == 1


# AUTH-02
def test_login_staff_success(authentication_app: Flask) -> None:
    client = authentication_app.test_client()

    response = client.post(
        "/login",
        json={
            "login_id": "test_staff_01",
            "password": "staff-01-password",
        },
    )

    assert response.status_code == 200
    assert response.json == {"message": "Login successful"}

    with client.session_transaction() as flask_session:
        assert flask_session["user_id"] == 2


# AUTH-03
def test_login_student_fail(authentication_app: Flask) -> None:
    client = authentication_app.test_client()

    response = client.post(
        "/login",
        json={
            "login_id": "test_student_01",
            "password": "wrong-student-01-password",
        },
    )

    assert response.status_code == 401
    assert response.json == {"error": "Invalid credentials"}

    with client.session_transaction() as flask_session:
        assert "user_id" not in flask_session


# AUTH-04
def test_login_non_existing_user(authentication_app: Flask) -> None:
    client = authentication_app.test_client()

    response = client.post(
        "/login",
        json={
            "login_id": "test_student_02",
            "password": "student-02-password",
        },
    )

    assert response.status_code == 401
    assert response.json == {"error": "Invalid credentials"}

    with client.session_transaction() as flask_session:
        assert "user_id" not in flask_session

# AUTH-05
def test_refuse_login_system(authentication_app: Flask) -> None:
    client = authentication_app.test_client()

    response = client.post(
        "/login",
        json={
            "login_id": "system",
            "password": "system-password",
        },
    )

    assert response.status_code == 401
    assert response.json == {"error": "Invalid credentials"}

    with client.session_transaction() as flask_session:
        assert "user_id" not in flask_session

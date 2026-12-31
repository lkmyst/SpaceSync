from flask import Flask


# AUTH-06
def test_logout_authenticated_session(authentication_app: Flask) -> None:
    client = authentication_app.test_client()

    # Establish an authenticated session
    response = client.post(
        "/login",
        json={
            "login_id": "test_student_01",
            "password": "student-01-password",
        },
    )

    assert response.status_code == 200

    # test logout route
    response = client.post("/logout")

    assert response.status_code == 204

    with client.session_transaction() as flask_session:
        assert "user_id" not in flask_session

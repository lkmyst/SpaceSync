from flask import current_app, jsonify, request, session
from sqlalchemy import select
from sqlalchemy.orm import Session, sessionmaker
from werkzeug.security import check_password_hash

from spacesync.authentication import authentication_bp
from spacesync.models.enums import UserType
from spacesync.models.user import User


@authentication_bp.post("/login")
def login():
    # Receive request
    data = request.get_json(silent=True)
    if data is None:
        return jsonify({"error": "Bad request"}), 400

    # Validation
    if not isinstance(data, dict):
        return jsonify({"error": "Invalid request body"}), 400

    if "login_id" not in data:
        return jsonify({"error": "Missing login_id"}), 400
    if "password" not in data:
        return jsonify({"error": "Missing password"}), 400

    login_id = data["login_id"]
    password = data["password"]

    if not isinstance(login_id, str):
        return jsonify({"error": "Invalid login_id"}), 400
    if not isinstance(password, str):
        return jsonify({"error": "Invalid password"}), 400

    if login_id.strip() == "":
        return jsonify({"error": "Empty login_id"}), 400
    if password == "":
        return jsonify({"error": "Empty password"}), 400

    # Authentication
    database_session_factory: sessionmaker[Session] = current_app.extensions[
        "spacesync_database_session_factory"
    ]
    with database_session_factory() as database_session:
        user = database_session.scalar(select(User).where(User.login_id == login_id))

        if user is None:
            return jsonify({"error": "Invalid credentials"}), 401

        if user.user_type is UserType.SYSTEM or user.password_hash is None:
            return jsonify({"error": "Invalid credentials"}), 401

        if not check_password_hash(user.password_hash, password):
            return jsonify({"error": "Invalid credentials"}), 401

        user_id = user.user_id

        session.clear()
        session["user_id"] = user_id

    return jsonify({"message": "Login successful"}), 200


@authentication_bp.post("/logout")
def logout():
    session.clear()
    return "", 204

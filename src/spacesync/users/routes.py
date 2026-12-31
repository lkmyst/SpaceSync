from flask import jsonify

from spacesync.users import users_bp


# TODO:
@users_bp.get("/me")
def get_current_user():
    return jsonify({"error": "Not implemented"}), 501

from flask import jsonify, render_template, redirect, request, url_for
from flask_jwt_extended import create_access_token, get_jwt_identity, jwt_required

from app import get_app
from app.exceptions import CustomException
from app.managers.user import UserManager
from app.managers.stat import StatManager


app = get_app()
app.app_context().push()


@app.route("/", methods=["GET"])
def main():
    return render_template("login.html")


@app.route("/login", methods=["POST"])
def login():
    email = request.json.get("email", None)
    password = request.json.get("password", None)

    user = UserManager().get_user_by_email(email)
    if not user:
        raise CustomException(message="Bad username or password", status_code=401)

    access_token = create_access_token(identity=str(user.id))
    return jsonify(token=access_token)


@app.route("/analyze", methods=["GET"])
def analyze():
    return render_template("analyze.html")


@app.route("/api/analyze", methods=["POST"])
@jwt_required()
def api_analyze():
    current_user_id = get_jwt_identity()
    data = request.get_json()
    text = data.get("text")

    # Example to create a stat
    stat = StatManager().create_stat(text, 5, 2)

    # ... Test here ...

    return jsonify(
        {"transformed_text": "...", "stats": {"modified_chars": 0, "removed_words": 0}}
    )


@app.route("/api/stats", methods=["GET"])
@jwt_required()
def api_stats():
    current_user_id = get_jwt_identity()

    # ... Test here ...

    return jsonify(
        {"total_analyses": 0, "total_modified_chars": 0, "total_removed_words": 0}
    )


@app.errorhandler(CustomException)
def handle_invalid_usage(error: CustomException):
    response = jsonify({"errors": [error.message]})

    response.status_code = error.status_code
    return response

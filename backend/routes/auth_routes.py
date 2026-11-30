from flask import Blueprint, jsonify, request
from flask_jwt_extended import (
    create_access_token,
    jwt_required,
    get_jwt_identity
)
import bcrypt

auth_bp = Blueprint(
    "auth",
    __name__,
    url_prefix="/api/auth"
)

# Temporary in-memory user storage
users = []


def find_user_by_email(email):
    for user in users:
        if user["email"].lower() == email.lower():
            return user
    return None


# =========================
# REGISTER
# =========================
@auth_bp.route("/register", methods=["POST"])
def register():

    data = request.get_json()

    if not data:
        return jsonify({
            "status": "error",
            "message": "Registration data is required"
        }), 400

    name = data.get("name")
    email = data.get("email")
    password = data.get("password")
    role = data.get("role", "farmer").lower()

    if not name:
        return jsonify({
            "status": "error",
            "message": "Name is required"
        }), 400

    if not email:
        return jsonify({
            "status": "error",
            "message": "Email is required"
        }), 400

    if not password:
        return jsonify({
            "status": "error",
            "message": "Password is required"
        }), 400

    # Now admin is also supported
    if role not in ["farmer", "buyer", "admin"]:
        return jsonify({
            "status": "error",
            "message": "Role must be farmer, buyer or admin"
        }), 400

    # Prevent duplicate email
    if find_user_by_email(email):
        return jsonify({
            "status": "error",
            "message": "User with this email already exists"
        }), 409

    # Hash password
    password_hash = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")

    user = {
        "id": len(users) + 1,
        "name": name,
        "email": email,
        "password": password_hash,
        "role": role,
        "reward_points": 0
    }

    users.append(user)

    return jsonify({
        "status": "success",
        "message": "User registered successfully",
        "user": {
            "id": user["id"],
            "name": user["name"],
            "email": user["email"],
            "role": user["role"]
        }
    }), 201


# =========================
# LOGIN
# =========================
@auth_bp.route("/login", methods=["POST"])
def login():

    data = request.get_json()

    if not data:
        return jsonify({
            "status": "error",
            "message": "Login data is required"
        }), 400

    email = data.get("email")
    password = data.get("password")

    if not email:
        return jsonify({
            "status": "error",
            "message": "Email is required"
        }), 400

    if not password:
        return jsonify({
            "status": "error",
            "message": "Password is required"
        }), 400

    user = find_user_by_email(email)

    if not user:
        return jsonify({
            "status": "error",
            "message": "Invalid email or password"
        }), 401

    password_correct = bcrypt.checkpw(
        password.encode("utf-8"),
        user["password"].encode("utf-8")
    )

    if not password_correct:
        return jsonify({
            "status": "error",
            "message": "Invalid email or password"
        }), 401

    # JWT identity must be a string
    access_token = create_access_token(
        identity=str(user["id"])
    )

    return jsonify({
        "status": "success",
        "message": "Login successful",
        "access_token": access_token,
        "user": {
            "id": user["id"],
            "name": user["name"],
            "email": user["email"],
            "role": user["role"],
            "reward_points": user.get("reward_points", 0)
        }
    }), 200


# =========================
# PROFILE
# =========================
@auth_bp.route("/profile", methods=["GET"])
@jwt_required()
def profile():

    user_id = get_jwt_identity()

    for user in users:
        if str(user["id"]) == str(user_id):

            return jsonify({
                "status": "success",
                "user": {
                    "id": user["id"],
                    "name": user["name"],
                    "email": user["email"],
                    "role": user["role"],
                    "reward_points": user.get("reward_points", 0)
                }
            }), 200

    return jsonify({
        "status": "error",
        "message": "User not found"
    }), 404
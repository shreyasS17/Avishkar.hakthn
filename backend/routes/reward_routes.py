from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity


reward_bp = Blueprint(
    "reward",
    __name__,
    url_prefix="/api/rewards"
)


# ==========================================================
# TEMPORARY REWARD STORAGE
# ==========================================================

rewards = {}


# ==========================================================
# CREATE DEFAULT REWARD ACCOUNT
# ==========================================================

def create_default_reward(user_id):

    if user_id not in rewards:

        rewards[user_id] = {
            "user_id": user_id,
            "points": 0,
            "level": "Bronze"
        }


# ==========================================================
# UPDATE REWARD LEVEL
# ==========================================================

def update_reward_level(user_id):

    points = rewards[user_id]["points"]

    if points >= 1000:

        rewards[user_id]["level"] = "Gold"

    elif points >= 500:

        rewards[user_id]["level"] = "Silver"

    else:

        rewards[user_id]["level"] = "Bronze"


# ==========================================================
# GET REWARD POINTS
# ==========================================================

@reward_bp.route("", methods=["GET"])
@jwt_required()
def get_rewards():

    user_id = get_jwt_identity()

    create_default_reward(user_id)

    return jsonify({
        "status": "success",
        "rewards": rewards[user_id]
    }), 200


# ==========================================================
# ADD REWARD POINTS
# ==========================================================

@reward_bp.route("/add", methods=["POST"])
@jwt_required()
def add_points():

    user_id = get_jwt_identity()

    data = request.get_json()

    if not data:

        return jsonify({
            "status": "error",
            "message": "Reward data is required"
        }), 400

    points = data.get("points")

    if points is None or points <= 0:

        return jsonify({
            "status": "error",
            "message": "Points must be greater than 0"
        }), 400

    create_default_reward(user_id)

    rewards[user_id]["points"] += points

    update_reward_level(user_id)

    return jsonify({
        "status": "success",
        "message": "Reward points added successfully",
        "rewards": rewards[user_id]
    }), 200


# ==========================================================
# ADD REWARD FROM TRANSACTION
# ==========================================================

@reward_bp.route("/transaction-reward", methods=["POST"])
@jwt_required()
def transaction_reward():

    user_id = get_jwt_identity()

    data = request.get_json()

    if not data:

        return jsonify({
            "status": "error",
            "message": "Transaction data is required"
        }), 400

    amount = data.get("amount")

    if amount is None or amount <= 0:

        return jsonify({
            "status": "error",
            "message": "Transaction amount must be greater than 0"
        }), 400

    # ------------------------------------------------------
    # REWARD CALCULATION
    # ------------------------------------------------------

    points = int(amount // 100)

    # Minimum 1 point for a successful transaction
    if points < 1:
        points = 1

    create_default_reward(user_id)

    rewards[user_id]["points"] += points

    update_reward_level(user_id)

    return jsonify({

        "status": "success",

        "message": "Reward points generated from transaction",

        "transaction_amount": amount,

        "points_earned": points,

        "rewards": rewards[user_id]

    }), 200


# ==========================================================
# REWARD SUMMARY
# ==========================================================

@reward_bp.route("/summary", methods=["GET"])
@jwt_required()
def reward_summary():

    user_id = get_jwt_identity()

    create_default_reward(user_id)

    points = rewards[user_id]["points"]

    if points >= 1000:

        next_level = None
        points_needed = 0

    elif points >= 500:

        next_level = "Gold"
        points_needed = 1000 - points

    else:

        next_level = "Silver"
        points_needed = 500 - points

    return jsonify({

        "status": "success",

        "summary": {

            "user_id": user_id,

            "current_points": points,

            "current_level": rewards[user_id]["level"],

            "next_level": next_level,

            "points_needed": points_needed

        }

    }), 200
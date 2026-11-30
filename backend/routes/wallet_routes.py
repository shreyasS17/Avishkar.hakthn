from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity

wallet_bp = Blueprint("wallet", __name__, url_prefix="/api/wallet")

wallets = {}
transactions = []


def create_wallet(user_id):
    if user_id not in wallets:
        wallets[user_id] = {
            "user_id": user_id,
            "balance": 0.0
        }


@wallet_bp.route("", methods=["GET"])
@jwt_required()
def get_wallet():

    user_id = get_jwt_identity()

    create_wallet(user_id)

    return jsonify({
        "status": "success",
        "wallet": wallets[user_id]
    }), 200


@wallet_bp.route("/add-money", methods=["POST"])
@jwt_required()
def add_money():

    user_id = get_jwt_identity()

    data = request.get_json()

    if not data:
        return jsonify({
            "status": "error",
            "message": "Wallet data is required"
        }), 400

    amount = data.get("amount")

    if amount is None:
        return jsonify({
            "status": "error",
            "message": "Amount is required"
        }), 400

    try:
        amount = float(amount)
    except:
        return jsonify({
            "status": "error",
            "message": "Amount must be a number"
        }), 400

    if amount <= 0:
        return jsonify({
            "status": "error",
            "message": "Amount must be greater than 0"
        }), 400

    create_wallet(user_id)

    wallets[user_id]["balance"] += amount

    transaction = {
        "transaction_id": len(transactions) + 1,
        "user_id": user_id,
        "buyer_id": user_id,
        "type": "credit",
        "amount": amount,
        "description": "Money added to wallet",
        "status": "completed"
    }

    transactions.append(transaction)

    return jsonify({
        "status": "success",
        "message": "Money added successfully",
        "wallet": wallets[user_id],
        "transaction": transaction
    }), 200


@wallet_bp.route("/pay", methods=["POST"])
@jwt_required()
def pay():

    user_id = get_jwt_identity()

    data = request.get_json()

    if not data:
        return jsonify({
            "status": "error",
            "message": "Payment data is required"
        }), 400

    amount = data.get("amount")

    if amount is None:
        return jsonify({
            "status": "error",
            "message": "Amount is required"
        }), 400

    try:
        amount = float(amount)
    except:
        return jsonify({
            "status": "error",
            "message": "Amount must be a number"
        }), 400

    if amount <= 0:
        return jsonify({
            "status": "error",
            "message": "Amount must be greater than 0"
        }), 400

    create_wallet(user_id)

    balance = wallets[user_id]["balance"]

    if balance < amount:
        return jsonify({
            "status": "error",
            "message": "Insufficient wallet balance",
            "wallet_balance": balance
        }), 400

    wallets[user_id]["balance"] -= amount

    transaction_id = len(transactions) + 1

    transaction = {
        "transaction_id": transaction_id,
        "user_id": user_id,
        "buyer_id": user_id,
        "type": "debit",
        "amount": amount,
        "description": "Payment completed",
        "status": "completed"
    }

    transactions.append(transaction)

    # Reward points
    from routes.reward_routes import (
        rewards,
        create_default_reward,
        update_reward_level
    )

    create_default_reward(user_id)

    reward_points = int(amount // 100)

    if reward_points < 1:
        reward_points = 1

    rewards[user_id]["points"] += reward_points

    update_reward_level(user_id)

    return jsonify({
        "status": "success",
        "message": "Payment completed successfully",
        "transaction": transaction,
        "transaction_id": transaction_id,
        "amount_paid": amount,
        "wallet_balance": wallets[user_id]["balance"],
        "reward": {
            "points_earned": reward_points,
            "total_points": rewards[user_id]["points"],
            "level": rewards[user_id]["level"]
        }
    }), 200


@wallet_bp.route("/transactions", methods=["GET"])
@jwt_required()
def get_transactions():

    user_id = get_jwt_identity()

    user_transactions = []

    for transaction in transactions:

        transaction_user_id = transaction.get("user_id")

        # Also support transactions created by the bid payment system
        if transaction_user_id is None:
            transaction_user_id = transaction.get("buyer_id")

        if str(transaction_user_id) == str(user_id):
            user_transactions.append(transaction)

    return jsonify({
        "status": "success",
        "count": len(user_transactions),
        "transactions": user_transactions
    }), 200
from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity


buyer_bp = Blueprint(
    "buyer",
    __name__,
    url_prefix="/api/buyer"
)


@buyer_bp.route("/dashboard", methods=["GET"])
@jwt_required()
def buyer_dashboard():

    user_id = get_jwt_identity()

    return jsonify({
        "status": "success",
        "message": "Buyer dashboard API is working",
        "buyer": {
            "id": user_id,
            "name": "Buyer",
            "role": "buyer",
            "wallet_balance": 0,
            "active_bids": 0,
            "completed_transactions": 0
        }
    }), 200
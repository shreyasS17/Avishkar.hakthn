from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity


farmer_bp = Blueprint(
    "farmer",
    __name__,
    url_prefix="/api/farmer"
)


@farmer_bp.route("/dashboard", methods=["GET"])
@jwt_required()
def farmer_dashboard():

    user_id = get_jwt_identity()

    return jsonify({
        "status": "success",
        "message": "Farmer dashboard API is working",
        "farmer": {
            "id": user_id,
            "name": "Ravi",
            "role": "farmer",
            "reward_points": 0,
            "products": 0,
            "total_sales": 0
        }
    }), 200
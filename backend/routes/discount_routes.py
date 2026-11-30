from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity

discount_bp = Blueprint(
    "discount",
    __name__,
    url_prefix="/api/discounts"
)

# Temporary in-memory storage
# Database can be connected later by the database teammate.
discounts = []
redemptions = []


# ---------------------------------------------------
# ADD COMPANY DISCOUNT
# ---------------------------------------------------

@discount_bp.route("", methods=["POST"])
@jwt_required()
def create_discount():

    user_id = get_jwt_identity()

    data = request.get_json()

    if not data:
        return jsonify({
            "status": "error",
            "message": "Discount data is required"
        }), 400

    company_name = data.get("company_name")
    title = data.get("title")
    description = data.get("description")
    discount_percent = data.get("discount_percent")
    points_required = data.get("points_required")

    if not company_name:
        return jsonify({
            "status": "error",
            "message": "Company name is required"
        }), 400

    if not title:
        return jsonify({
            "status": "error",
            "message": "Discount title is required"
        }), 400

    if not description:
        description = ""

    if discount_percent is None:
        return jsonify({
            "status": "error",
            "message": "Discount percentage is required"
        }), 400

    if points_required is None:
        return jsonify({
            "status": "error",
            "message": "Points required is required"
        }), 400

    try:
        discount_percent = float(discount_percent)
        points_required = int(points_required)
    except:
        return jsonify({
            "status": "error",
            "message": "Discount percentage must be a number and points must be an integer"
        }), 400

    if discount_percent <= 0 or discount_percent > 100:
        return jsonify({
            "status": "error",
            "message": "Discount percentage must be between 1 and 100"
        }), 400

    if points_required < 0:
        return jsonify({
            "status": "error",
            "message": "Points cannot be negative"
        }), 400

    discount = {
        "discount_id": len(discounts) + 1,
        "company_name": company_name,
        "title": title,
        "description": description,
        "discount_percent": discount_percent,
        "points_required": points_required,
        "status": "active",
        "created_by": user_id
    }

    discounts.append(discount)

    return jsonify({
        "status": "success",
        "message": "Company discount created successfully",
        "discount": discount
    }), 201


# ---------------------------------------------------
# LIST AVAILABLE DISCOUNTS
# ---------------------------------------------------

@discount_bp.route("", methods=["GET"])
def get_discounts():

    active_discounts = []

    for discount in discounts:

        if discount["status"] == "active":
            active_discounts.append(discount)

    return jsonify({
        "status": "success",
        "count": len(active_discounts),
        "discounts": active_discounts
    }), 200


# ---------------------------------------------------
# GET SINGLE DISCOUNT
# ---------------------------------------------------

@discount_bp.route("/<int:discount_id>", methods=["GET"])
def get_discount(discount_id):

    for discount in discounts:

        if discount["discount_id"] == discount_id:

            return jsonify({
                "status": "success",
                "discount": discount
            }), 200

    return jsonify({
        "status": "error",
        "message": "Discount not found"
    }), 404


# ---------------------------------------------------
# REDEEM DISCOUNT
# ---------------------------------------------------

@discount_bp.route("/<int:discount_id>/redeem", methods=["POST"])
@jwt_required()
def redeem_discount(discount_id):

    user_id = get_jwt_identity()

    discount = None

    for item in discounts:

        if item["discount_id"] == discount_id:
            discount = item
            break

    if discount is None:
        return jsonify({
            "status": "error",
            "message": "Discount not found"
        }), 404

    if discount["status"] != "active":
        return jsonify({
            "status": "error",
            "message": "This discount is no longer active"
        }), 400

    # Import rewards from reward system
    from routes.reward_routes import rewards, create_default_reward

    create_default_reward(user_id)

    current_points = rewards[user_id]["points"]

    required_points = discount["points_required"]

    if current_points < required_points:

        return jsonify({
            "status": "error",
            "message": "Insufficient reward points",
            "current_points": current_points,
            "required_points": required_points,
            "points_needed": required_points - current_points
        }), 400

    # Deduct reward points
    rewards[user_id]["points"] -= required_points

    redemption = {
        "redemption_id": len(redemptions) + 1,
        "user_id": user_id,
        "discount_id": discount_id,
        "company_name": discount["company_name"],
        "discount_title": discount["title"],
        "discount_percent": discount["discount_percent"],
        "points_used": required_points,
        "status": "redeemed"
    }

    redemptions.append(redemption)

    return jsonify({
        "status": "success",
        "message": "Discount redeemed successfully",
        "redemption": redemption,
        "remaining_reward_points": rewards[user_id]["points"]
    }), 200


# ---------------------------------------------------
# MY REDEMPTIONS
# ---------------------------------------------------

@discount_bp.route("/my-redemptions", methods=["GET"])
@jwt_required()
def my_redemptions():

    user_id = get_jwt_identity()

    user_redemptions = []

    for redemption in redemptions:

        if str(redemption["user_id"]) == str(user_id):
            user_redemptions.append(redemption)

    return jsonify({
        "status": "success",
        "count": len(user_redemptions),
        "redemptions": user_redemptions
    }), 200
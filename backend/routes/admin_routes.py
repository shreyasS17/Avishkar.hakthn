from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from routes.auth_routes import users
from routes.product_routes import products
from routes.bidding_routes import bids
from routes.wallet_routes import transactions
from routes.reward_routes import rewards
from routes.tool_routes import tools
from routes.discount_routes import discounts, redemptions


admin_bp = Blueprint(
    "admin",
    __name__,
    url_prefix="/api/admin"
)


# ---------------------------------------------------
# ADMIN CHECK
# ---------------------------------------------------

def is_admin(user_id):

    for user in users:

        if str(user["id"]) == str(user_id):

            return user.get("role") == "admin"

    return False


# ---------------------------------------------------
# ADMIN DASHBOARD
# ---------------------------------------------------

@admin_bp.route("/dashboard", methods=["GET"])
@jwt_required()
def admin_dashboard():

    user_id = get_jwt_identity()

    if not is_admin(user_id):

        return jsonify({
            "status": "error",
            "message": "Admin access required"
        }), 403

    return jsonify({

        "status": "success",

        "dashboard": {

            "total_users": len(users),

            "total_products": len(products),

            "total_bids": len(bids),

            "total_transactions": len(transactions),

            "total_rewards": len(rewards),

            "total_tools": len(tools),

            "total_discounts": len(discounts),

            "total_redemptions": len(redemptions)

        }

    }), 200


# ---------------------------------------------------
# VIEW ALL USERS
# ---------------------------------------------------

@admin_bp.route("/users", methods=["GET"])
@jwt_required()
def get_users():

    user_id = get_jwt_identity()

    if not is_admin(user_id):

        return jsonify({
            "status": "error",
            "message": "Admin access required"
        }), 403

    return jsonify({

        "status": "success",

        "count": len(users),

        "users": users

    }), 200


# ---------------------------------------------------
# VIEW ALL PRODUCTS
# ---------------------------------------------------

@admin_bp.route("/products", methods=["GET"])
@jwt_required()
def get_products():

    user_id = get_jwt_identity()

    if not is_admin(user_id):

        return jsonify({
            "status": "error",
            "message": "Admin access required"
        }), 403

    return jsonify({

        "status": "success",

        "count": len(products),

        "products": products

    }), 200


# ---------------------------------------------------
# VIEW ALL BIDS
# ---------------------------------------------------

@admin_bp.route("/bids", methods=["GET"])
@jwt_required()
def get_bids():

    user_id = get_jwt_identity()

    if not is_admin(user_id):

        return jsonify({
            "status": "error",
            "message": "Admin access required"
        }), 403

    return jsonify({

        "status": "success",

        "count": len(bids),

        "bids": bids

    }), 200


# ---------------------------------------------------
# VIEW ALL TRANSACTIONS
# ---------------------------------------------------

@admin_bp.route("/transactions", methods=["GET"])
@jwt_required()
def get_transactions():

    user_id = get_jwt_identity()

    if not is_admin(user_id):

        return jsonify({
            "status": "error",
            "message": "Admin access required"
        }), 403

    return jsonify({

        "status": "success",

        "count": len(transactions),

        "transactions": transactions

    }), 200


# ---------------------------------------------------
# VIEW ALL REWARDS
# ---------------------------------------------------

@admin_bp.route("/rewards", methods=["GET"])
@jwt_required()
def get_rewards():

    user_id = get_jwt_identity()

    if not is_admin(user_id):

        return jsonify({
            "status": "error",
            "message": "Admin access required"
        }), 403

    return jsonify({

        "status": "success",

        "count": len(rewards),

        "rewards": rewards

    }), 200


# ---------------------------------------------------
# VIEW ALL TOOLS
# ---------------------------------------------------

@admin_bp.route("/tools", methods=["GET"])
@jwt_required()
def get_tools():

    user_id = get_jwt_identity()

    if not is_admin(user_id):

        return jsonify({
            "status": "error",
            "message": "Admin access required"
        }), 403

    return jsonify({

        "status": "success",

        "count": len(tools),

        "tools": tools

    }), 200


# ---------------------------------------------------
# VIEW ALL DISCOUNTS
# ---------------------------------------------------

@admin_bp.route("/discounts", methods=["GET"])
@jwt_required()
def get_discounts():

    user_id = get_jwt_identity()

    if not is_admin(user_id):

        return jsonify({
            "status": "error",
            "message": "Admin access required"
        }), 403

    return jsonify({

        "status": "success",

        "count": len(discounts),

        "discounts": discounts

    }), 200


# ---------------------------------------------------
# VIEW ALL REDEMPTIONS
# ---------------------------------------------------

@admin_bp.route("/redemptions", methods=["GET"])
@jwt_required()
def get_redemptions():

    user_id = get_jwt_identity()

    if not is_admin(user_id):

        return jsonify({
            "status": "error",
            "message": "Admin access required"
        }), 403

    return jsonify({

        "status": "success",

        "count": len(redemptions),

        "redemptions": redemptions

    }), 200
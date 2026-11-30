from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity


# ==========================================================
# BIDDING BLUEPRINT
# ==========================================================

bidding_bp = Blueprint(
    "bidding",
    __name__,
    url_prefix="/api/bids"
)


# ==========================================================
# TEMPORARY STORAGE
# ==========================================================

bids = []


# ==========================================================
# PLACE BID
# ==========================================================

@bidding_bp.route("", methods=["POST"])
@jwt_required()
def place_bid():

    buyer_id = get_jwt_identity()

    data = request.get_json()

    if not data:
        return jsonify({
            "status": "error",
            "message": "Bid data is required"
        }), 400

    product_id = data.get("product_id")
    bid_price = data.get("bid_price")
    quantity = data.get("quantity")

    if product_id is None:
        return jsonify({
            "status": "error",
            "message": "Product ID is required"
        }), 400

    if bid_price is None:
        return jsonify({
            "status": "error",
            "message": "Bid price is required"
        }), 400

    if quantity is None:
        return jsonify({
            "status": "error",
            "message": "Quantity is required"
        }), 400

    try:
        product_id = int(product_id)
        bid_price = float(bid_price)
        quantity = float(quantity)
    except:
        return jsonify({
            "status": "error",
            "message": "Invalid bid values"
        }), 400

    if bid_price <= 0:
        return jsonify({
            "status": "error",
            "message": "Bid price must be greater than 0"
        }), 400

    if quantity <= 0:
        return jsonify({
            "status": "error",
            "message": "Quantity must be greater than 0"
        }), 400

    new_bid = {

        "bid_id": len(bids) + 1,

        "product_id": product_id,

        "buyer_id": buyer_id,

        "bid_price": bid_price,

        "quantity": quantity,

        "total_amount": bid_price * quantity,

        "status": "pending"

    }

    bids.append(new_bid)

    return jsonify({

        "status": "success",

        "message": "Bid placed successfully",

        "bid": new_bid

    }), 201


# ==========================================================
# GET BIDS
# ==========================================================

@bidding_bp.route("", methods=["GET"])
@jwt_required()
def get_bids():

    user_id = get_jwt_identity()

    user_bids = []

    for bid in bids:

        if (
            bid["buyer_id"] == user_id
            or bid.get("farmer_id") == user_id
        ):

            user_bids.append(bid)

    return jsonify({

        "status": "success",

        "count": len(user_bids),

        "bids": user_bids

    }), 200


# ==========================================================
# GET SINGLE BID
# ==========================================================

@bidding_bp.route("/<int:bid_id>", methods=["GET"])
@jwt_required()
def get_single_bid(bid_id):

    for bid in bids:

        if bid["bid_id"] == bid_id:

            return jsonify({

                "status": "success",

                "bid": bid

            }), 200

    return jsonify({

        "status": "error",

        "message": "Bid not found"

    }), 404


# ==========================================================
# ACCEPT BID
# ==========================================================

@bidding_bp.route("/<int:bid_id>/accept", methods=["PUT"])
@jwt_required()
def accept_bid(bid_id):

    farmer_id = get_jwt_identity()

    found_bid = None

    for bid in bids:

        if bid["bid_id"] == bid_id:

            found_bid = bid

            break

    if found_bid is None:

        return jsonify({

            "status": "error",

            "message": "Bid not found"

        }), 404

    if found_bid["status"] != "pending":

        return jsonify({

            "status": "error",

            "message": "This bid has already been processed"

        }), 400

    found_bid["farmer_id"] = farmer_id

    found_bid["accepted_by"] = farmer_id

    found_bid["status"] = "accepted"

    return jsonify({

        "status": "success",

        "message": "Bid accepted successfully",

        "bid": found_bid

    }), 200


# ==========================================================
# REJECT BID
# ==========================================================

@bidding_bp.route("/<int:bid_id>/reject", methods=["PUT"])
@jwt_required()
def reject_bid(bid_id):

    user_id = get_jwt_identity()

    found_bid = None

    for bid in bids:

        if bid["bid_id"] == bid_id:

            found_bid = bid

            break

    if found_bid is None:

        return jsonify({

            "status": "error",

            "message": "Bid not found"

        }), 404

    if found_bid["status"] != "pending":

        return jsonify({

            "status": "error",

            "message": "This bid has already been processed"

        }), 400

    found_bid["status"] = "rejected"

    found_bid["rejected_by"] = user_id

    return jsonify({

        "status": "success",

        "message": "Bid rejected successfully",

        "bid": found_bid

    }), 200


# ==========================================================
# PAY FOR ACCEPTED BID
# ==========================================================

@bidding_bp.route("/<int:bid_id>/pay", methods=["POST"])
@jwt_required()
def pay_for_bid(bid_id):

    buyer_id = get_jwt_identity()

    # ------------------------------------------------------
    # Find bid
    # ------------------------------------------------------

    found_bid = None

    for bid in bids:

        if bid["bid_id"] == bid_id:

            found_bid = bid

            break

    if found_bid is None:

        return jsonify({

            "status": "error",

            "message": "Bid not found"

        }), 404

    # ------------------------------------------------------
    # Check bid status
    # ------------------------------------------------------

    if found_bid["status"] != "accepted":

        return jsonify({

            "status": "error",

            "message": "Only an accepted bid can be paid"

        }), 400

    # ------------------------------------------------------
    # Make sure buyer owns the bid
    # ------------------------------------------------------

    if found_bid["buyer_id"] != buyer_id:

        return jsonify({

            "status": "error",

            "message": "Only the buyer who placed this bid can make the payment"

        }), 403

    # ------------------------------------------------------
    # Import wallet storage
    # ------------------------------------------------------

    from routes.wallet_routes import (
        wallets,
        transactions,
        create_wallet
    )

    # ------------------------------------------------------
    # Create buyer wallet
    # ------------------------------------------------------

    create_wallet(buyer_id)

    total_amount = found_bid["total_amount"]

    balance = wallets[buyer_id]["balance"]

    # ------------------------------------------------------
    # Check balance
    # ------------------------------------------------------

    if balance < total_amount:

        return jsonify({

            "status": "error",

            "message": "Insufficient wallet balance",

            "required_amount": total_amount,

            "wallet_balance": balance,

            "amount_needed": total_amount - balance

        }), 400

    # ------------------------------------------------------
    # Deduct payment
    # ------------------------------------------------------

    wallets[buyer_id]["balance"] -= total_amount

    # ------------------------------------------------------
    # Create transaction
    # ------------------------------------------------------

    transaction_id = len(transactions) + 1

    transaction = {

        "transaction_id": transaction_id,

        "bid_id": bid_id,

        "buyer_id": buyer_id,

        "farmer_id": found_bid.get("farmer_id"),

        "product_id": found_bid["product_id"],

        "amount": total_amount,

        "type": "bid_payment",

        "status": "completed",

        "description": "Payment for accepted agricultural bid"

    }

    transactions.append(transaction)

    # ------------------------------------------------------
    # Update bid
    # ------------------------------------------------------

    found_bid["status"] = "paid"

    found_bid["transaction_id"] = transaction_id

    # ------------------------------------------------------
    # Automatic reward points
    # ------------------------------------------------------

    from routes.reward_routes import (
        rewards,
        create_default_reward,
        update_reward_level
    )

    create_default_reward(buyer_id)

    reward_points = int(total_amount // 100)

    if reward_points < 1:

        reward_points = 1

    rewards[buyer_id]["points"] += reward_points

    update_reward_level(buyer_id)

    # ------------------------------------------------------
    # Final response
    # ------------------------------------------------------

    return jsonify({

        "status": "success",

        "message": "Bid payment completed successfully",

        "transaction": transaction,

        "bid": found_bid,

        "wallet": {

            "balance": wallets[buyer_id]["balance"]

        },

        "reward": {

            "points_earned": reward_points,

            "total_points": rewards[buyer_id]["points"],

            "level": rewards[buyer_id]["level"]

        }

    }), 200
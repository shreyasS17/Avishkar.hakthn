from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required


market_bp = Blueprint(
    "market",
    __name__,
    url_prefix="/api/market"
)


# ---------------------------------------------------
# SAMPLE MARKET PRICE DATA
# ---------------------------------------------------

market_prices = [

    {
        "crop": "wheat",
        "market": "Mysuru APMC",
        "price_per_kg": 32,
        "quality": "Good"
    },

    {
        "crop": "wheat",
        "market": "Bengaluru APMC",
        "price_per_kg": 35,
        "quality": "Good"
    },

    {
        "crop": "wheat",
        "market": "Mandya APMC",
        "price_per_kg": 30,
        "quality": "Good"
    },

    {
        "crop": "rice",
        "market": "Mysuru APMC",
        "price_per_kg": 42,
        "quality": "Premium"
    },

    {
        "crop": "rice",
        "market": "Bengaluru APMC",
        "price_per_kg": 45,
        "quality": "Premium"
    },

    {
        "crop": "rice",
        "market": "Mandya APMC",
        "price_per_kg": 40,
        "quality": "Good"
    },

    {
        "crop": "tomato",
        "market": "Mysuru APMC",
        "price_per_kg": 28,
        "quality": "Good"
    },

    {
        "crop": "tomato",
        "market": "Bengaluru APMC",
        "price_per_kg": 35,
        "quality": "Good"
    },

    {
        "crop": "tomato",
        "market": "Mandya APMC",
        "price_per_kg": 25,
        "quality": "Good"
    },

    {
        "crop": "maize",
        "market": "Mysuru APMC",
        "price_per_kg": 24,
        "quality": "Good"
    },

    {
        "crop": "maize",
        "market": "Bengaluru APMC",
        "price_per_kg": 27,
        "quality": "Good"
    },

    {
        "crop": "maize",
        "market": "Mandya APMC",
        "price_per_kg": 22,
        "quality": "Good"
    },

    {
        "crop": "potato",
        "market": "Mysuru APMC",
        "price_per_kg": 30,
        "quality": "Good"
    },

    {
        "crop": "potato",
        "market": "Bengaluru APMC",
        "price_per_kg": 34,
        "quality": "Premium"
    },

    {
        "crop": "potato",
        "market": "Mandya APMC",
        "price_per_kg": 27,
        "quality": "Good"
    }
]


# ---------------------------------------------------
# GET ALL MARKET PRICES
# ---------------------------------------------------

@market_bp.route("/prices", methods=["GET"])
def get_market_prices():

    crop = request.args.get("crop")

    if crop:

        crop = crop.lower().strip()

        results = []

        for item in market_prices:

            if item["crop"] == crop:
                results.append(item)

    else:

        results = market_prices

    return jsonify({
        "status": "success",
        "count": len(results),
        "prices": results
    }), 200


# ---------------------------------------------------
# AI PRICE COMPARISON
# ---------------------------------------------------

@market_bp.route("/compare", methods=["GET"])
@jwt_required()
def compare_prices():

    crop = request.args.get("crop")

    if not crop:

        return jsonify({
            "status": "error",
            "message": "Crop name is required"
        }), 400

    crop = crop.lower().strip()

    prices = []

    for item in market_prices:

        if item["crop"] == crop:
            prices.append(item)

    if len(prices) == 0:

        return jsonify({
            "status": "error",
            "message": "No market price data available for this crop"
        }), 404

    lowest_market = min(
        prices,
        key=lambda x: x["price_per_kg"]
    )

    highest_market = max(
        prices,
        key=lambda x: x["price_per_kg"]
    )

    average_price = sum(
        item["price_per_kg"]
        for item in prices
    ) / len(prices)

    recommendation = (
        f"Best market for {crop} is "
        f"{highest_market['market']} because it currently offers "
        f"the highest price of ₹{highest_market['price_per_kg']} per kg."
    )

    return jsonify({

        "status": "success",

        "crop": crop,

        "market_comparison": prices,

        "analysis": {

            "lowest_price": lowest_market["price_per_kg"],

            "lowest_price_market":
                lowest_market["market"],

            "highest_price":
                highest_market["price_per_kg"],

            "highest_price_market":
                highest_market["market"],

            "average_price":
                round(average_price, 2)

        },

        "ai_recommendation": recommendation

    }), 200


# ---------------------------------------------------
# AI MARKET RECOMMENDATION
# ---------------------------------------------------

@market_bp.route("/recommend", methods=["GET"])
@jwt_required()
def recommend_market():

    crop = request.args.get("crop")

    if not crop:

        return jsonify({
            "status": "error",
            "message": "Crop name is required"
        }), 400

    crop = crop.lower().strip()

    prices = [
        item
        for item in market_prices
        if item["crop"] == crop
    ]

    if len(prices) == 0:

        return jsonify({
            "status": "error",
            "message": "No market information available for this crop"
        }), 404

    best_market = max(
        prices,
        key=lambda x: x["price_per_kg"]
    )

    average_price = sum(
        item["price_per_kg"]
        for item in prices
    ) / len(prices)

    difference = (
        best_market["price_per_kg"]
        - average_price
    )

    return jsonify({

        "status": "success",

        "crop": crop,

        "recommended_market": {
            "market": best_market["market"],
            "price_per_kg": best_market["price_per_kg"],
            "quality": best_market["quality"]
        },

        "average_market_price":
            round(average_price, 2),

        "price_advantage":
            round(difference, 2),

        "recommendation":
            f"Sell {crop} at {best_market['market']} "
            f"where the current price is ₹"
            f"{best_market['price_per_kg']} per kg."

    }), 200
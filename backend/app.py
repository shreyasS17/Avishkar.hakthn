from flask import Flask, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager

from routes.auth_routes import auth_bp
from routes.farmer_routes import farmer_bp
from routes.product_routes import product_bp
from routes.buyer_routes import buyer_bp
from routes.bidding_routes import bidding_bp
from routes.wallet_routes import wallet_bp
from routes.reward_routes import reward_bp
from routes.ai_routes import ai_bp
from routes.tool_routes import tool_bp
from routes.discount_routes import discount_bp
from routes.market_routes import market_bp
from routes.admin_routes import admin_bp


app = Flask(__name__)

# ---------------------------------------------------
# CORS
# ---------------------------------------------------

CORS(app)


# ---------------------------------------------------
# JWT CONFIGURATION
# ---------------------------------------------------

app.config["JWT_SECRET_KEY"] = "agriconnect-secret-key-2026"

JWTManager(app)


# ---------------------------------------------------
# REGISTER BLUEPRINTS
# ---------------------------------------------------

app.register_blueprint(auth_bp)
app.register_blueprint(farmer_bp)
app.register_blueprint(product_bp)
app.register_blueprint(buyer_bp)
app.register_blueprint(bidding_bp)
app.register_blueprint(wallet_bp)
app.register_blueprint(reward_bp)
app.register_blueprint(ai_bp)
app.register_blueprint(tool_bp)
app.register_blueprint(discount_bp)
app.register_blueprint(market_bp)
app.register_blueprint(admin_bp)


# ---------------------------------------------------
# HOME
# ---------------------------------------------------

@app.route("/")
def home():

    return jsonify({
        "message": "AgriConnect Backend is Running!",
        "status": "success"
    })


# ---------------------------------------------------
# HEALTH CHECK
# ---------------------------------------------------

@app.route("/api/health")
def health_check():

    return jsonify({
        "status": "success",
        "message": "Backend API is healthy"
    })


# ---------------------------------------------------
# API DOCUMENTATION
# ---------------------------------------------------

@app.route("/api")
def api_documentation():

    return jsonify({

        "status": "success",

        "project": "AgriConnect",

        "message": "AgriConnect API is running",

        "apis": {

            "authentication": {
                "register": "POST /api/auth/register",
                "login": "POST /api/auth/login",
                "profile": "GET /api/auth/profile"
            },

            "farmer": {
                "dashboard":
                    "GET /api/farmer/dashboard"
            },

            "products": {
                "create":
                    "POST /api/products",

                "list":
                    "GET /api/products",

                "search":
                    "GET /api/products/search?q=wheat",

                "single_product":
                    "GET /api/products/<product_id>"
            },

            "buyer": {
                "dashboard":
                    "GET /api/buyer/dashboard"
            },

            "bidding": {
                "place_bid":
                    "POST /api/bids",

                "my_bids":
                    "GET /api/bids",

                "single_bid":
                    "GET /api/bids/<bid_id>",

                "accept_bid":
                    "PUT /api/bids/<bid_id>/accept",

                "reject_bid":
                    "PUT /api/bids/<bid_id>/reject",

                "pay_bid":
                    "POST /api/bids/<bid_id>/pay"
            },

            "wallet": {
                "wallet":
                    "GET /api/wallet",

                "add_money":
                    "POST /api/wallet/add-money",

                "payment":
                    "POST /api/wallet/pay",

                "transactions":
                    "GET /api/wallet/transactions"
            },

            "rewards": {
                "rewards":
                    "GET /api/rewards",

                "add_points":
                    "POST /api/rewards/add",

                "transaction_reward":
                    "POST /api/rewards/transaction-reward",

                "summary":
                    "GET /api/rewards/summary"
            },

            "ai": {
                "health":
                    "GET /api/ai/health",

                "languages":
                    "GET /api/ai/languages",

                "voice_languages":
                    "GET /api/ai/voice/languages",

                "chat":
                    "POST /api/ai/chat"
            },

            "tools": {
                "create_tool":
                    "POST /api/tools",

                "list_tools":
                    "GET /api/tools",

                "search_tools":
                    "GET /api/tools/search?q=weeder",

                "single_tool":
                    "GET /api/tools/<tool_id>",

                "update_tool":
                    "PUT /api/tools/<tool_id>",

                "delete_tool":
                    "DELETE /api/tools/<tool_id>"
            },

            "discounts": {
                "create_discount":
                    "POST /api/discounts",

                "list_discounts":
                    "GET /api/discounts",

                "single_discount":
                    "GET /api/discounts/<discount_id>",

                "redeem_discount":
                    "POST /api/discounts/<discount_id>/redeem",

                "my_redemptions":
                    "GET /api/discounts/my-redemptions"
            },

            "market": {
                "prices":
                    "GET /api/market/prices?crop=wheat",

                "compare":
                    "GET /api/market/compare?crop=wheat",

                "recommend":
                    "GET /api/market/recommend?crop=wheat"
            },

            "admin": {
                "dashboard":
                    "GET /api/admin/dashboard",

                "users":
                    "GET /api/admin/users",

                "products":
                    "GET /api/admin/products",

                "bids":
                    "GET /api/admin/bids",

                "transactions":
                    "GET /api/admin/transactions",

                "rewards":
                    "GET /api/admin/rewards",

                "tools":
                    "GET /api/admin/tools",

                "discounts":
                    "GET /api/admin/discounts",

                "redemptions":
                    "GET /api/admin/redemptions"
            }

        }

    })


# ---------------------------------------------------
# START SERVER
# ---------------------------------------------------

if __name__ == "__main__":

    app.run(
        debug=True,
        port=5000
    )
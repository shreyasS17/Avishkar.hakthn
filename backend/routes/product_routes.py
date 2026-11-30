from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity


product_bp = Blueprint(
    "product",
    __name__,
    url_prefix="/api/products"
)


# Temporary product storage
products = []


# ---------------------------------------------------
# ADD PRODUCT
# ---------------------------------------------------

@product_bp.route("", methods=["POST"])
@jwt_required()
def add_product():

    farmer_id = get_jwt_identity()

    data = request.get_json()

    if not data:
        return jsonify({
            "status": "error",
            "message": "No product data received"
        }), 400

    name = data.get("name")
    category = data.get("category")
    quantity = data.get("quantity")
    price = data.get("price")
    unit = data.get("unit")

    if not name or not category or not quantity or not price or not unit:
        return jsonify({
            "status": "error",
            "message": "Name, category, quantity, price and unit are required"
        }), 400

    product = {
        "id": len(products) + 1,
        "farmer_id": farmer_id,
        "name": name,
        "category": category,
        "quantity": quantity,
        "price": price,
        "unit": unit
    }

    products.append(product)

    return jsonify({
        "status": "success",
        "message": "Product added successfully",
        "product": product
    }), 201


# ---------------------------------------------------
# GET ALL PRODUCTS
# ---------------------------------------------------

@product_bp.route("", methods=["GET"])
def get_products():

    return jsonify({
        "status": "success",
        "count": len(products),
        "products": products
    }), 200


# ---------------------------------------------------
# GET SINGLE PRODUCT
# ---------------------------------------------------

@product_bp.route("/<int:product_id>", methods=["GET"])
def get_product(product_id):

    for product in products:

        if product["id"] == product_id:

            return jsonify({
                "status": "success",
                "product": product
            }), 200

    return jsonify({
        "status": "error",
        "message": "Product not found"
    }), 404


# ---------------------------------------------------
# SEARCH PRODUCTS
# ---------------------------------------------------

@product_bp.route("/search", methods=["GET"])
def search_products():

    search = request.args.get("q", "").lower()

    results = []

    for product in products:

        if (
            search in product["name"].lower()
            or search in product["category"].lower()
        ):
            results.append(product)

    return jsonify({
        "status": "success",
        "count": len(results),
        "products": results
    }), 200
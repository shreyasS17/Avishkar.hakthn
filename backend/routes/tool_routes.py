from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity


tool_bp = Blueprint(
    "tool",
    __name__,
    url_prefix="/api/tools"
)


# ==========================================================
# TEMPORARY TOOL STORAGE
# ==========================================================

tools = []


# ==========================================================
# ADD AGRICULTURAL TOOL
# ==========================================================

@tool_bp.route("", methods=["POST"])
@jwt_required()
def add_tool():

    seller_id = get_jwt_identity()

    data = request.get_json()

    if not data:
        return jsonify({
            "status": "error",
            "message": "Tool data is required"
        }), 400

    name = data.get("name")
    category = data.get("category")
    price = data.get("price")
    description = data.get("description")
    location = data.get("location")

    if not name or not category or price is None or not description or not location:
        return jsonify({
            "status": "error",
            "message": "Name, category, price, description and location are required"
        }), 400

    tool = {
        "id": len(tools) + 1,
        "seller_id": seller_id,
        "name": name,
        "category": category,
        "price": price,
        "description": description,
        "location": location,
        "status": "available"
    }

    tools.append(tool)

    return jsonify({
        "status": "success",
        "message": "Agricultural tool listed successfully",
        "tool": tool
    }), 201


# ==========================================================
# GET ALL TOOLS
# ==========================================================

@tool_bp.route("", methods=["GET"])
def get_tools():

    return jsonify({
        "status": "success",
        "count": len(tools),
        "tools": tools
    }), 200


# ==========================================================
# GET SINGLE TOOL
# ==========================================================

@tool_bp.route("/<int:tool_id>", methods=["GET"])
def get_tool(tool_id):

    for tool in tools:

        if tool["id"] == tool_id:

            return jsonify({
                "status": "success",
                "tool": tool
            }), 200

    return jsonify({
        "status": "error",
        "message": "Tool not found"
    }), 404


# ==========================================================
# SEARCH TOOLS
# ==========================================================

@tool_bp.route("/search", methods=["GET"])
def search_tools():

    query = request.args.get("q", "").lower()

    results = []

    for tool in tools:

        if (
            query in tool["name"].lower()
            or query in tool["category"].lower()
            or query in tool["description"].lower()
            or query in tool["location"].lower()
        ):
            results.append(tool)

    return jsonify({
        "status": "success",
        "count": len(results),
        "tools": results
    }), 200


# ==========================================================
# UPDATE TOOL
# ==========================================================

@tool_bp.route("/<int:tool_id>", methods=["PUT"])
@jwt_required()
def update_tool(tool_id):

    seller_id = get_jwt_identity()

    data = request.get_json()

    for tool in tools:

        if tool["id"] == tool_id:

            if str(tool["seller_id"]) != str(seller_id):

                return jsonify({
                    "status": "error",
                    "message": "You can update only your own tools"
                }), 403

            if data.get("name"):
                tool["name"] = data["name"]

            if data.get("category"):
                tool["category"] = data["category"]

            if data.get("price") is not None:
                tool["price"] = data["price"]

            if data.get("description"):
                tool["description"] = data["description"]

            if data.get("location"):
                tool["location"] = data["location"]

            return jsonify({
                "status": "success",
                "message": "Tool updated successfully",
                "tool": tool
            }), 200

    return jsonify({
        "status": "error",
        "message": "Tool not found"
    }), 404


# ==========================================================
# DELETE TOOL
# ==========================================================

@tool_bp.route("/<int:tool_id>", methods=["DELETE"])
@jwt_required()
def delete_tool(tool_id):

    seller_id = get_jwt_identity()

    for tool in tools:

        if tool["id"] == tool_id:

            if str(tool["seller_id"]) != str(seller_id):

                return jsonify({
                    "status": "error",
                    "message": "You can delete only your own tools"
                }), 403

            tools.remove(tool)

            return jsonify({
                "status": "success",
                "message": "Tool deleted successfully"
            }), 200

    return jsonify({
        "status": "error",
        "message": "Tool not found"
    }), 404
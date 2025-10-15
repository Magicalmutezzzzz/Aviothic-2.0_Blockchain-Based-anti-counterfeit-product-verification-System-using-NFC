# backend/routes/verify.py
"""
Verify endpoint - returns product metadata and owner for a tokenId.
"""

from flask import Blueprint, jsonify
from services import database

bp = Blueprint("verify", __name__)

@bp.route("/verify/<int:tokenId>", methods=["GET"])
def verify(tokenId: int):
    product = database.get_product_by_token(tokenId)
    if not product:
        return jsonify({"verified": False, "message": "Token not found", "metadata": None}), 404

    metadata = {
        "name": product.get("name"),
        "serial": product.get("serial"),
        "model": product.get("model"),
        "manufactureDate": product.get("manufactureDate"),
        "tokenURI": product.get("tokenURI")
    }
    response = {
        "verified": bool(product.get("verified", True)),
        "metadata": metadata,
        "owner": product.get("owner")
    }
    return jsonify(response), 200
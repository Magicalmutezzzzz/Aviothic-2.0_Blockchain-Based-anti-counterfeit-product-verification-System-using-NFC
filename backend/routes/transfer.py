# backend/routes/transfer.py
"""
Transfer endpoint - updates off-chain owner. For on-chain transfers, the frontend
should perform the MetaMask transaction and then the backend should be updated
(e.g. via event listener). This simple endpoint updates MongoDB owner field.
"""

from flask import Blueprint, request, jsonify
from services import database

bp = Blueprint("transfer", __name__)

@bp.route("/transfer", methods=["POST"])
def transfer():
    data = request.get_json() or {}
    tokenId = data.get("tokenId")
    new_owner = data.get("recipient")

    if tokenId is None or not new_owner:
        return jsonify({"success": False, "error": "Provide tokenId and recipient"}), 400

    ok = database.update_owner(tokenId, new_owner)
    if not ok:
        return jsonify({"success": False, "error": "Transfer failed (token not found)"}), 404

    return jsonify({"success": True, "tokenId": tokenId, "newOwner": new_owner}), 200
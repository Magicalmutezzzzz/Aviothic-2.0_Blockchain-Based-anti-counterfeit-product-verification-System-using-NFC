"""
backend/routes/products.py
Defensive verify, register and transfer endpoints with verbose traceback logging
(useful during development).
"""
import traceback
from flask import Blueprint, request, jsonify
from services import database, blockchain

bp = Blueprint("products", __name__, url_prefix="")

def json_error(message, code=400, details=None):
    payload = {"error": message}
    if details is not None:
        payload["details"] = details
    return jsonify(payload), code

@bp.route("/verify/<int:token_id>", methods=["GET"])
def verify(token_id):
    """
    GET /verify/<token_id>
    Returns: JSON with product info + owner_in_db + owner_on_chain (nullable)
    """
    try:
        print(f"[verify] token_id={token_id}")

        # 1) fetch product from DB
        # Be tolerant if function missing: try alternative names
        get_fn = getattr(database, "get_product_by_token", None) or getattr(database, "find_product_by_token", None)
        if not callable(get_fn):
            print("[verify] WARNING: database.get_product_by_token not found. Checking fallback in-memory.")
            return json_error("Database function get_product_by_token not implemented", 500)

        product = get_fn(int(token_id))
        if not product:
            return json_error(f"Product with token {token_id} not found", 404)

        # Build response
        resp = {
            "tokenId": int(product.get("tokenId")) if product.get("tokenId") is not None else token_id,
            "serial": product.get("serial"),
            "manufacturer": product.get("manufacturer"),
            "metadata": product.get("metadata", {}),
            "owner_in_db": product.get("owner"),
            "owner_on_chain": None,
        }

        # 2) blockchain owner lookup (guarded)
        owner_fn = getattr(blockchain, "owner_of", None)
        if callable(owner_fn):
            try:
                owner_on_chain = owner_fn(int(token_id))
                resp["owner_on_chain"] = owner_on_chain
            except Exception as e:
                # log full traceback but do not fail the whole request
                print("[verify] blockchain.owner_of raised exception:")
                traceback.print_exc()
                resp["owner_on_chain"] = None
        else:
            # No blockchain owner function available
            resp["owner_on_chain"] = None

        return jsonify(resp), 200

    except Exception as exc:
        # Print full traceback into console for debugging
        print("[verify] Exception occurred:")
        traceback.print_exc()
        # Return JSON error (so frontend gets parseable response)
        return jsonify({
            "error": "Internal server error in /verify",
            "exception_type": type(exc).__name__,
            "exception_message": str(exc)
        }), 500


@bp.route("/products", methods=["POST"])
def register_product():
    """
    POST /products
    Body: { tokenId, serial, manufacturer, metadata?, owner? }
    """
    try:
        data = request.get_json(force=True)
        if not data:
            return json_error("Missing JSON body", 400)

        tokenId = data.get("tokenId")
        if tokenId is None:
            return json_error("tokenId is required", 400)

        save_fn = getattr(database, "save_product", None) or getattr(database, "insert_product", None)
        if not callable(save_fn):
            return json_error("Database save function not implemented", 500)

        product_doc = {
            "tokenId": int(tokenId),
            "serial": data.get("serial"),
            "manufacturer": data.get("manufacturer"),
            "metadata": data.get("metadata", {}),
            "owner": data.get("owner"),
        }

        saved = save_fn(product_doc)
        return jsonify({"ok": True, "saved": saved}), 201

    except Exception as exc:
        print("[register_product] Exception:")
        traceback.print_exc()
        return jsonify({"error": "Internal server error in /products", "exception": str(exc)}), 500


@bp.route("/transfer", methods=["POST"])
def transfer():
    """
    POST /transfer
    Body: { tokenId, from, to }
    """
    try:
        data = request.get_json(force=True)
        if not data:
            return json_error("Missing JSON body", 400)

        tokenId = data.get("tokenId")
        new_owner = data.get("to")
        if tokenId is None or new_owner is None:
            return json_error("tokenId and to fields are required", 400)

        update_fn = getattr(database, "update_owner", None) or getattr(database, "set_owner", None)
        if not callable(update_fn):
            return json_error("Database update function not implemented", 500)

        updated = update_fn(int(tokenId), new_owner)

        # Optional blockchain transfer (best-effort)
        tx_result = None
        transfer_fn = getattr(blockchain, "transfer_ownership", None)
        if callable(transfer_fn):
            try:
                tx_result = transfer_fn(int(tokenId), new_owner)
            except Exception as e:
                print("[transfer] blockchain.transfer_ownership failed:")
                traceback.print_exc()
                tx_result = {"error": str(e)}

        return jsonify({"ok": True, "updated": updated, "tx": tx_result}), 200

    except Exception as exc:
        print("[transfer] Exception:")
        traceback.print_exc()
        return jsonify({"error": "Internal server error in /transfer", "exception": str(exc)}), 500

"""
backend/services/database.py

Simple DB abstraction for ResQTech:
- Uses MongoDB (MONGO_URI env var) if available.
- Falls back to an in-memory dict for quick dev if Mongo is not reachable.
- Exposes functions used by routes: get_product_by_token, save_product, update_owner, list_products, etc.
"""

import os
import time
import traceback

try:
    from pymongo import MongoClient, errors as pymongo_errors
    PYMONGO_AVAILABLE = True
except Exception:
    PYMONGO_AVAILABLE = False

# config
MONGO_URI = os.environ.get("MONGO_URI", "mongodb://127.0.0.1:27017/resqtech_db")
DB_NAME = os.environ.get("MONGO_DB_NAME", None)  # optional override; if None will use DB from URI path
COLLECTION_NAME = os.environ.get("MONGO_COLLECTION", "products")

# in-memory fallback store
_inmem = {}
_inmem_next_id = 1

# Mongo client and collection (if available and connected)
_mongo_client = None
_db = None
_collection = None
_mongo_ready = False

def _init_mongo():
    global _mongo_client, _db, _collection, _mongo_ready
    if not PYMONGO_AVAILABLE:
        print("[database] pymongo not installed - using in-memory store")
        _mongo_ready = False
        return

    try:
        _mongo_client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=2000)
        # attempt to trigger server selection
        _mongo_client.server_info()
        # determine DB name
        if DB_NAME:
            _db = _mongo_client[DB_NAME]
        else:
            # parse db from URI path if present, else default to 'resqtech_db'
            parts = MONGO_URI.split("/")
            db_from_uri = parts[-1] if len(parts) and parts[-1] else None
            _db = _mongo_client[db_from_uri] if db_from_uri else _mongo_client["resqtech_db"]
        _collection = _db[COLLECTION_NAME]
        _mongo_ready = True
        print(f"[database] Connected to MongoDB at {MONGO_URI} - DB: {_db.name}, Collection: {COLLECTION_NAME}")
    except Exception as e:
        print("[database] Could not connect to MongoDB, falling back to in-memory store. Error:")
        traceback.print_exc()
        _mongo_ready = False

# initialize on import
_init_mongo()


# ---------------------------
# Helper conversions
# ---------------------------
def _normalize_token(token):
    try:
        return int(token)
    except Exception:
        try:
            return int(str(token).strip())
        except Exception:
            return token


# ---------------------------
# Public API
# ---------------------------

def get_product_by_token(tokenId):
    """
    Return product dict for integer tokenId, or None if not found.
    """
    token = _normalize_token(tokenId)
    if _mongo_ready:
        try:
            doc = _collection.find_one({"tokenId": token}, {"_id": 0})
            if doc:
                # Ensure tokenId integer
                doc["tokenId"] = int(doc.get("tokenId"))
            return doc
        except Exception:
            print("[database] MongoDB error in get_product_by_token:")
            traceback.print_exc()
            return None
    else:
        # in-memory lookup
        for k, v in _inmem.items():
            if int(v.get("tokenId", -1)) == int(token):
                return dict(v)  # return a shallow copy
        return None

# alias
find_product_by_token = get_product_by_token
get_product = get_product_by_token


def save_product(product_doc):
    """
    Insert or replace product document.
    Expects product_doc to contain at least tokenId.
    Returns inserted/updated document (without _id).
    """
    if product_doc is None:
        raise ValueError("product_doc is required")

    if "tokenId" not in product_doc:
        raise ValueError("product_doc.tokenId is required")

    token = _normalize_token(product_doc["tokenId"])

    # normalize fields
    product = {
        "tokenId": int(token),
        "serial": product_doc.get("serial"),
        "manufacturer": product_doc.get("manufacturer"),
        "metadata": product_doc.get("metadata", {}),
        "owner": product_doc.get("owner"),
        "created_at": product_doc.get("created_at") or int(time.time())
    }

    if _mongo_ready:
        try:
            # upsert by tokenId
            _collection.update_one({"tokenId": product["tokenId"]}, {"$set": product}, upsert=True)
            # return the product as stored
            return product
        except Exception:
            print("[database] MongoDB error in save_product:")
            traceback.print_exc()
            return None
    else:
        # in-memory store — use tokenId as key (string)
        _inmem[str(product["tokenId"])] = dict(product)
        return dict(product)

# alias
insert_product = save_product


def update_owner(tokenId, new_owner):
    """
    Update the owner field of the product with tokenId.
    Returns number of modified docs (1) or 0 if not found.
    """
    token = _normalize_token(tokenId)
    if _mongo_ready:
        try:
            res = _collection.update_one({"tokenId": int(token)}, {"$set": {"owner": new_owner}})
            return res.modified_count
        except Exception:
            print("[database] MongoDB error in update_owner:")
            traceback.print_exc()
            return 0
    else:
        key = str(int(token))
        if key in _inmem:
            _inmem[key]["owner"] = new_owner
            return 1
        return 0

# alias
set_owner = update_owner


def list_products(limit=100):
    """
    Return list of product dicts (no _id fields).
    """
    if _mongo_ready:
        try:
            docs = list(_collection.find({}, {"_id": 0}).limit(int(limit)))
            # ensure tokenId ints
            for d in docs:
                if "tokenId" in d:
                    try:
                        d["tokenId"] = int(d["tokenId"])
                    except Exception:
                        pass
            return docs
        except Exception:
            print("[database] MongoDB error in list_products:")
            traceback.print_exc()
            return []
    else:
        return [dict(v) for v in _inmem.values()][:limit]


def ensure_indexes():
    """
    Convenience function for development - ensures an index on tokenId.
    """
    if _mongo_ready:
        try:
            _collection.create_index("tokenId", unique=True)
            print("[database] Ensured index on tokenId")
        except Exception:
            print("[database] Failed to create index on tokenId:")
            traceback.print_exc()

# optional helper for tests
def clear_inmemory():
    global _inmem, _inmem_next_id
    _inmem = {}
    _inmem_next_id = 1

# end of file

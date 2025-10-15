# backend/services/blockchain.py
import os
import json
import time
from typing import Optional, Dict, Any

from web3 import Web3
from eth_account import Account

# Read environment variables (assumes backend loads .env already)
WEB3_RPC = os.environ.get("WEB3_RPC", "http://127.0.0.1:8545")
CONTRACT_ADDRESS = os.environ.get("CONTRACT_ADDRESS", "")  # must be hex string
CONTRACT_ABI_PATH = os.environ.get("CONTRACT_ABI_PATH", "./contracts/abi.json")
SIGNER_PRIVATE_KEY = os.environ.get("SIGNER_PRIVATE_KEY", "")
SIGNER_ADDRESS = os.environ.get("SIGNER_ADDRESS", "")
CHAIN_ID = int(os.environ.get("CHAIN_ID", "1337"))

# Initialize web3
w3 = Web3(Web3.HTTPProvider(WEB3_RPC))

# Load ABI
ABI = None
contract = None

def _load_abi() -> Optional[Any]:
    global ABI, contract
    try:
        if not os.path.exists(CONTRACT_ABI_PATH):
            print(f"[blockchain] ABI missing at {CONTRACT_ABI_PATH} — contract functionality disabled.")
            return None
        with open(CONTRACT_ABI_PATH, "r") as f:
            ABI = json.load(f)
        if CONTRACT_ADDRESS and ABI:
            try:
                checksum = Web3.to_checksum_address(CONTRACT_ADDRESS)
            except Exception as e:
                print("[blockchain] invalid CONTRACT_ADDRESS in env:", e)
                checksum = None
            if checksum:
                contract = w3.eth.contract(address=checksum, abi=ABI)
                print(f"[blockchain] contract loaded at {checksum}")
        return ABI
    except Exception as e:
        print("[blockchain] error loading ABI:", e)
        return None

_load_abi()

def is_connected() -> bool:
    try:
        return w3.is_connected()
    except Exception:
        return False

def _safe_int(token_id) -> int:
    # Accept numeric or numeric-string
    try:
        return int(token_id)
    except Exception:
        raise ValueError("token_id must be integer-like")

def owner_of(token_id) -> Optional[str]:
    """
    Query contract.ownerOf(tokenId).
    Returns checksum address string or None if not available.
    """
    if contract is None:
        # not configured
        print("[blockchain] owner_of called but contract not loaded")
        return None

    token_id = _safe_int(token_id)
    try:
        owner = contract.functions.ownerOf(token_id).call()
        # normalize to checksum
        return Web3.to_checksum_address(owner)
    except Exception as e:
        # if token not minted or function fails, return None and log
        print("[blockchain] owner_of error:", e)
        return None

def transfer_ownership(token_id: int, to_address: str, from_address: Optional[str] = None, wait_for_receipt: bool = True) -> Dict[str, Any]:
    """
    Transfer ownership of an ERC721 token (safeTransferFrom).
    Requires SIGNER_PRIVATE_KEY to be set (the signer must be approved/owner).
    Returns a dict with success/txhash/receipt/error
    """
    if contract is None:
        return {"error": "Contract not configured"}

    if not SIGNER_PRIVATE_KEY:
        return {"error": "Missing SIGNER_PRIVATE_KEY in env"}

    # normalize addresses
    try:
        to_addr = Web3.to_checksum_address(to_address)
    except Exception:
        return {"error": "Invalid to_address"}

    # default from_address to SIGNER_ADDRESS env
    if not from_address:
        if not SIGNER_ADDRESS:
            return {"error": "SIGNER_ADDRESS not configured"}
        from_address = SIGNER_ADDRESS

    try:
        from_addr = Web3.to_checksum_address(from_address)
    except Exception:
        return {"error": "Invalid from_address"}

    token_id = _safe_int(token_id)

    try:
        # Choose an appropriate transfer function. We'll use safeTransferFrom(from,to,tokenId)
        txn = contract.functions.safeTransferFrom(from_addr, to_addr, token_id).build_transaction(
            {
                "from": from_addr,
                "nonce": w3.eth.get_transaction_count(from_addr),
                "chainId": CHAIN_ID,
                # gas/gasPrice estimation
            }
        )

        # estimate gas if available
        try:
            gas_est = w3.eth.estimate_gas(txn)
            txn["gas"] = int(gas_est * 1.2)  # add small buffer
        except Exception as e:
            # fallback
            txn.setdefault("gas", 300000)

        # get gas price / maxFee / maxPriority (depending on chain)
        try:
            # web3.eth.gas_price works for legacy chains
            txn.setdefault("gasPrice", w3.eth.gas_price)
        except Exception:
            pass

        # sign
        signed = Account.sign_transaction(txn, private_key=SIGNER_PRIVATE_KEY)
        raw = signed.rawTransaction
        tx_hash = w3.eth.send_raw_transaction(raw)
        tx_hex = tx_hash.hex()
        result = {"txhash": tx_hex}

        if wait_for_receipt:
            # wait up to 120s for receipt
            receipt = w3.eth.wait_for_transaction_receipt(tx_hash, timeout=120)
            result["receipt"] = dict(receipt)
        return result

    except Exception as e:
        print("[blockchain] transfer_ownership error:", e)
        return {"error": str(e)}

# utility for direct call from other modules
def contract_info() -> Dict[str, Any]:
    return {
        "connected": is_connected(),
        "contract_loaded": contract is not None,
        "contract_address": CONTRACT_ADDRESS,
        "rpc": WEB3_RPC,
    }
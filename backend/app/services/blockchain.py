import hashlib
import json
from datetime import datetime, timezone
from typing import Any, Dict
from app.core.settings import settings
from app.db.mongo import get_db

UTC = timezone.utc


def _now() -> str:
    return datetime.now(UTC).isoformat()


def _hash_payload(payload: Dict[str, Any]) -> str:
    raw = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.new(settings.hash_algorithm, raw).hexdigest()


def _mask_account(account: str) -> str:
    if len(account) <= 4:
        return "*" * len(account)
    return "*" * (len(account) - 4) + account[-4:]


def create_access_session(bank: str, branch: str, account: str) -> Dict[str, Any]:
    db = get_db()
    access_id = f"acc_{int(datetime.now(UTC).timestamp())}"
    doc = {
        "access_id": access_id,
        "bank": bank,
        "branch": branch,
        "account_masked": _mask_account(account),
        "created_at": _now(),
    }
    db[settings.access_collection].insert_one(doc)
    return doc


def create_transaction(payload: Dict[str, Any]) -> Dict[str, Any]:
    db = get_db()
    transaction_id = f"tx_{int(datetime.now(UTC).timestamp())}"
    tx = {
        "transaction_id": transaction_id,
        "access_id": payload["access_id"],
        "amount": payload["amount"],
        "currency": payload["currency"],
        "from_account": payload["from_account"],
        "to_account": payload["to_account"],
        "description": payload.get("description"),
        "created_at": _now(),
        "status": "confirmed",
    }
    db[settings.transactions_collection].insert_one(tx)
    return tx


def create_block(transaction: Dict[str, Any]) -> Dict[str, Any]:
    db = get_db()
    blocks_col = db[settings.blocks_collection]
    last_block = blocks_col.find_one(sort=[("index", -1)])
    index = (last_block["index"] + 1) if last_block else 1
    prev_hash = last_block["hash"] if last_block else "GENESIS"
    block_payload = {
        "index": index,
        "timestamp": _now(),
        "transaction": transaction,
        "prev_hash": prev_hash,
    }
    block_hash = _hash_payload(block_payload)
    block = {**block_payload, "hash": block_hash}
    blocks_col.insert_one(block)
    return block


def verify_chain() -> bool:
    db = get_db()
    blocks = list(db[settings.blocks_collection].find({}, {"_id": 0}).sort("index", 1))
    prev_hash = "GENESIS"
    for block in blocks:
        payload = {
            "index": block["index"],
            "timestamp": block["timestamp"],
            "transaction": block["transaction"],
            "prev_hash": block["prev_hash"],
        }
        expected_hash = _hash_payload(payload)
        if block["hash"] != expected_hash:
            return False
        if block["prev_hash"] != prev_hash:
            return False
        prev_hash = block["hash"]
    return True

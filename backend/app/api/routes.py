from fastapi import APIRouter, HTTPException
from app.core.settings import settings
from app.db.mongo import get_db
from app.models.access import AccessRequest
from app.models.transaction import TransactionRequest
from app.services.blockchain import create_access_session, create_transaction, create_block, verify_chain

router = APIRouter()


@router.post("/access/login")
def access_login(payload: AccessRequest):
    session = create_access_session(payload.bank, payload.branch, payload.account)
    return {"ok": True, "session": session}


@router.post("/transactions")
def create_transaction_endpoint(payload: TransactionRequest):
    db = get_db()
    access = db[settings.access_collection].find_one({"access_id": payload.access_id})
    if not access:
        raise HTTPException(status_code=403, detail="Access not found")

    tx = create_transaction(payload.model_dump())
    block = create_block(tx)
    return {"ok": True, "transaction": tx, "block": block}


@router.get("/transactions")
def list_transactions():
    db = get_db()
    items = list(db[settings.transactions_collection].find({}, {"_id": 0}).sort("created_at", -1).limit(50))
    return {"items": items}


@router.get("/blocks")
def list_blocks():
    db = get_db()
    items = list(db[settings.blocks_collection].find({}, {"_id": 0}).sort("index", -1).limit(50))
    return {"items": items}


@router.get("/chain/verify")
def verify_chain_endpoint():
    return {"ok": True, "valid": verify_chain()}

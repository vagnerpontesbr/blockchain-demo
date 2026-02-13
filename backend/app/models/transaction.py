from pydantic import BaseModel
from typing import Optional


class TransactionRequest(BaseModel):
    access_id: str
    amount: float
    currency: str
    from_account: str
    to_account: str
    description: Optional[str] = None


class Transaction(BaseModel):
    transaction_id: str
    access_id: str
    amount: float
    currency: str
    from_account: str
    to_account: str
    description: Optional[str]
    created_at: str
    status: str

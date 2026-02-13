from pydantic import BaseModel
from typing import Any, Dict


class Block(BaseModel):
    index: int
    timestamp: str
    transaction: Dict[str, Any]
    prev_hash: str
    hash: str

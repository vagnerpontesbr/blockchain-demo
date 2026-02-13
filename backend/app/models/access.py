from pydantic import BaseModel


class AccessRequest(BaseModel):
    bank: str
    branch: str
    account: str


class AccessSession(BaseModel):
    access_id: str
    bank: str
    branch: str
    account_masked: str
    created_at: str

from datetime import datetime
from typing import List

from src.main.api.models.base_model import BaseModel

class Transaction(BaseModel):
    transaction_id: int
    type: str
    amount: int
    from_account_id: int | None = None
    to_account_id: int | None = None
    created_at: datetime

class TransactionHistoryResponse(BaseModel):
    id: int
    number: int
    balance: float
    transactions: List[Transaction]
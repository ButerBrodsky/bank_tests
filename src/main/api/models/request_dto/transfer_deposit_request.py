from src.main.api.models.base_model import BaseModel


class TransferDepositRequest(BaseModel):
    from_account_id: int
    to_account_id: int
    amount: float

from src.main.api.models.base_model import BaseModel


class TransferDepositResponse(BaseModel):
    from_account_id: int
    to_account_id: int
    from_account_id_balance: float

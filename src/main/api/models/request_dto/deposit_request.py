from src.main.api.models.base_model import BaseModel

class DepositRequest(BaseModel):
    account_id: int
    amount: int
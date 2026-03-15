from src.main.api.models.base_model import BaseModel


class CreditRepayRequest(BaseModel):
    credit_id: int
    account_id: int
    amount: int
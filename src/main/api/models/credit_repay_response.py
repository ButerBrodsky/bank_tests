from src.main.api.models.base_model import BaseModel


class CreditRepayResponse(BaseModel):
    credit_id: int
    amount_deposited: int
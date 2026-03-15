from src.main.api.models.base_model import BaseModel


class CreditApplicationResponse(BaseModel):
    id: int
    amount: int
    term_months: int
    balance: int
    credit_id: int
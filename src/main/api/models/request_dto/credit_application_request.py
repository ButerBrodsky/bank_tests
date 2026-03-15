from src.main.api.models.base_model import BaseModel


class CreditApplicationRequest(BaseModel):
    account_id: int
    amount: int
    term_months: int
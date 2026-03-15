from dataclasses import dataclass

from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_application_response import CreditApplicationResponse


@dataclass
class UserWithCredit:
    user_request: CreateUserRequest
    user_account: CreateAccountResponse
    credit: CreditApplicationResponse

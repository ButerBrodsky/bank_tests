from dataclasses import dataclass

from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_request import CreateUserRequest


@dataclass
class UserWithTwoAccount:
    user_request: CreateUserRequest
    first_account: CreateAccountResponse
    second_account: CreateAccountResponse
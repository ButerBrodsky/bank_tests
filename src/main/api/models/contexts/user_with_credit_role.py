from dataclasses import dataclass

from src.main.api.models.response_dto.create_account_response import CreateAccountResponse
from src.main.api.models.request_dto.create_user_request import CreateUserRequest


@dataclass
class UserWithAccount:
    user_request: CreateUserRequest
    user_account: CreateAccountResponse
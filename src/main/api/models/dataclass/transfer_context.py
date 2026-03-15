from dataclasses import dataclass

from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_request import CreateUserRequest


@dataclass
class TransferContext:
    sender_user_request: CreateUserRequest
    sender_account: CreateAccountResponse
    receiver_account: CreateAccountResponse
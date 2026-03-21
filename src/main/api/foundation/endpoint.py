from dataclasses import dataclass
from enum import Enum
from typing import Optional, Type

from src.main.api.models.response_dto.transaction_history_response import TransactionHistoryResponse
from src.main.api.models.request_dto.credit_application_request import CreditApplicationRequest
from src.main.api.models.response_dto.credit_application_response import CreditApplicationResponse
from src.main.api.models.request_dto.credit_repay_request import CreditRepayRequest
from src.main.api.models.response_dto.credit_repay_response import CreditRepayResponse
from src.main.api.models.request_dto.deposit_request import DepositRequest
from src.main.api.models.response_dto.deposit_response import DepositResponse
from src.main.api.models.request_dto.transfer_deposit_request import TransferDepositRequest
from src.main.api.models.response_dto.transfer_deposit_response import TransferDepositResponse
from src.main.api.models.base_model import BaseModel
from src.main.api.models.response_dto.create_account_response import CreateAccountResponse
from src.main.api.models.request_dto.create_user_request import CreateUserRequest
from src.main.api.models.response_dto.create_user_response import CreateUserResponse
from src.main.api.models.request_dto.login_user_request import LoginUserRequest
from src.main.api.models.response_dto.login_user_response import LoginUserResponse


@dataclass
class EndpointConfiguration:
    url: str
    request_model: Optional[Type[BaseModel]]
    response_model: Optional[Type[BaseModel]]

class Endpoint(Enum):
    ADMIN_CREATE_USER = EndpointConfiguration(
        url="/admin/create",
        request_model=CreateUserRequest,
        response_model=CreateUserResponse
    )

    ADMIN_DELETE_USER = EndpointConfiguration(
        url="/admin/users",
        request_model=None,
        response_model=None
    )

    LOGIN_USER = EndpointConfiguration(
        url="/auth/token/login",
        request_model=LoginUserRequest,
        response_model=LoginUserResponse
    )

    CREATE_ACCOUNT = EndpointConfiguration(
        url="/account/create",
        request_model=None,
        response_model=CreateAccountResponse
    )

    REPLENISH_DEPOSIT = EndpointConfiguration(
        url="/account/deposit",
        request_model=DepositRequest,
        response_model=DepositResponse
    )

    TRANSFER_DEPOSIT = EndpointConfiguration(
        url="/account/transfer",
        request_model=TransferDepositRequest,
        response_model=TransferDepositResponse
    )

    CREDIT_APPLICATION = EndpointConfiguration(
        url="/credit/request",
        request_model=CreditApplicationRequest,
        response_model=CreditApplicationResponse
    )

    CREDIT_REPAY = EndpointConfiguration(
        url="/credit/repay",
        request_model=CreditRepayRequest,
        response_model=CreditRepayResponse
    )

    TRANSACTION_HISTORY = EndpointConfiguration(
        url="/account/transactions",
        request_model=None,
        response_model=TransactionHistoryResponse
    )
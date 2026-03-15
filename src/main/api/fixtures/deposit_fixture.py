from typing import Callable

import pytest

from src.main.api.models.request_dto.deposit_request import DepositRequest


@pytest.fixture
def deposit_request_valid(user_with_account, create_deposit_request) -> DepositRequest:
    account_id = user_with_account.user_account.id

    return create_deposit_request(account_id, 1000)


@pytest.fixture
def deposit_request_with_amount(user_with_account, create_deposit_request, amount) -> DepositRequest:
    account_id = user_with_account.user_account.id

    return create_deposit_request(account_id, amount)


@pytest.fixture
def deposit_request_invalid_account(user_with_account, create_deposit_request) -> DepositRequest:
    account_id = user_with_account.user_account.id + 10_000_000

    return create_deposit_request(account_id, 1000)


@pytest.fixture
def create_deposit_request() -> Callable:
    def create_deposit_request(user_account_id: int, amount: int):
        return DepositRequest(account_id=user_account_id, amount=amount)

    return create_deposit_request

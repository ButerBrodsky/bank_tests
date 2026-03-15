from typing import Callable

import pytest

from src.main.api.models.contexts.transfer_context import TransferContext
from src.main.api.models.request_dto.transfer_deposit_request import TransferDepositRequest


@pytest.fixture
def transfer_context_valid(create_transfer_context):
    return create_transfer_context(False, 5000)


@pytest.fixture
def transfer_context_same_user_valid(create_transfer_context):
    return create_transfer_context(True, 5000)


@pytest.fixture
def transfer_request_valid(transfer_context_valid, create_transfer_request):
    sender_account_id = transfer_context_valid.sender_account.id
    receiver_account_id = transfer_context_valid.receiver_account.id

    return create_transfer_request(sender_account_id, receiver_account_id, 1000)


@pytest.fixture
def transfer_request_with_amount(transfer_context_valid, create_transfer_request, amount):
    sender_account_id = transfer_context_valid.sender_account.id
    receiver_account_id = transfer_context_valid.receiver_account.id

    return create_transfer_request(sender_account_id, receiver_account_id, amount)


@pytest.fixture
def transfer_request_same_user_valid(transfer_context_same_user_valid, create_transfer_request):
    sender_account_id = transfer_context_same_user_valid.sender_account.id
    receiver_account_id = transfer_context_same_user_valid.receiver_account.id

    return create_transfer_request(sender_account_id, receiver_account_id, 1000)


@pytest.fixture
def transfer_request_invalid_account(transfer_context_valid, create_transfer_request):
    sender_account_id = transfer_context_valid.sender_account.id
    receiver_account_id = transfer_context_valid.receiver_account.id + + 10_000_000

    return create_transfer_request(sender_account_id, receiver_account_id, 1000)


@pytest.fixture
def create_transfer_request():
    def create_transfer_request(from_account_id: int, to_account_id: int, amount: int):
        return TransferDepositRequest(from_account_id=from_account_id, to_account_id=to_account_id, amount=amount)

    return create_transfer_request


@pytest.fixture
def create_transfer_context(api_manager, make_user_request, make_user_account) -> Callable:
    def create_transfer_context(acc_for_same_user: bool = False, sender_initial_balance: int = 0):
        sender_request = make_user_request()
        sender_account = make_user_account(sender_request, sender_initial_balance)

        if acc_for_same_user:
            receiver_request = sender_request
        else:
            receiver_request = make_user_request()

        receiver_account = make_user_account(receiver_request)
        ctx = TransferContext(sender_request, sender_account, receiver_account)
        ctx.receiver_user_request = receiver_request
        return ctx

    return create_transfer_context
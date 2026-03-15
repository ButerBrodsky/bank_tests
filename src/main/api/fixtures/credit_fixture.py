from typing import Callable

import pytest

from src.main.api.models.request_dto.credit_application_request import CreditApplicationRequest
from src.main.api.models.request_dto.credit_repay_request import CreditRepayRequest


@pytest.fixture
def credit_application_valid(user_with_account_and_credit_role,
                             create_credit_application_request) -> CreditApplicationRequest:
    user_account_id = user_with_account_and_credit_role.user_account.id

    return create_credit_application_request(user_account_id, 5000, 12)


@pytest.fixture
def credit_application_with_amount(user_with_account_and_credit_role, create_credit_application_request,
                                   amount: int) -> CreditApplicationRequest:
    user_account_id = user_with_account_and_credit_role.user_account.id

    return create_credit_application_request(user_account_id, amount, 12)


@pytest.fixture
def credit_application_with_term_months(user_with_account_and_credit_role, create_credit_application_request,
                                        term_months: int) -> CreditApplicationRequest:
    user_account_id = user_with_account_and_credit_role.user_account.id

    return create_credit_application_request(user_account_id, 5000, term_months)


@pytest.fixture
def credit_application_with_invalid_account(user_with_account_and_credit_role,
                                            create_credit_application_request) -> CreditApplicationRequest:
    user_account_id = user_with_account_and_credit_role.user_account.id + 10_000_000

    return create_credit_application_request(user_account_id, 5000, 12)


@pytest.fixture
def credit_repay_valid(user_with_credit, create_credit_repay_request) -> CreditRepayRequest:
    user_account_id = user_with_credit.user_account.id
    credit_id = user_with_credit.credit.credit_id
    amount = user_with_credit.credit.amount

    return create_credit_repay_request(user_account_id, credit_id, amount)


@pytest.fixture
def credit_repay_with_amount(create_credit_repay_request, user_with_credit, amount) -> CreditRepayRequest:
    user_account_id = user_with_credit.user_account.id
    credit_id = user_with_credit.credit.credit_id

    return create_credit_repay_request(user_account_id, credit_id, amount)


@pytest.fixture
def credit_repay_half_amount(user_with_credit_custom_amount, create_credit_repay_request) -> CreditRepayRequest:
    user_account_id = user_with_credit_custom_amount.user_account.id
    credit_id = user_with_credit_custom_amount.credit.credit_id
    amount = user_with_credit_custom_amount.credit.amount / 2

    return create_credit_repay_request(user_account_id, credit_id, amount)


@pytest.fixture
def create_credit_application_request() -> Callable:
    def create_credit_application_request(user_account_id: int, amount: int, term_months: int):
        return CreditApplicationRequest(account_id=user_account_id, amount=amount, term_months=term_months)

    return create_credit_application_request


@pytest.fixture
def create_credit_repay_request() -> Callable:
    def create_credit_repay_request(user_account_id: int, credit_id: int, amount: int):
        return CreditRepayRequest(account_id=user_account_id, credit_id=credit_id, amount=amount)

    return create_credit_repay_request

from typing import Callable, Tuple

import pytest

from src.main.api.models.dataclass.user_with_credit import UserWithCredit
from src.main.api.models.dataclass.user_with_credit_role import UserWithAccount
from src.main.api.models.dataclass.user_with_two_account import UserWithTwoAccount
from src.main.api.models.request_dto.deposit_request import DepositRequest
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.request_dto.create_user_request import CreateUserRequest


@pytest.fixture
def user_request(api_manager) -> CreateUserRequest:
    user_request = RandomModelGenerator.generate(CreateUserRequest)
    api_manager.admin_steps.create_user(user_request)
    return user_request


@pytest.fixture
def user_with_account(api_manager, user_request) -> UserWithAccount:
    return UserWithAccount(user_request, api_manager.user_steps.create_account(user_request))


@pytest.fixture
def user_with_credit(api_manager, user_with_account_and_credit_role, credit_application_valid) -> UserWithCredit:
    user_request = user_with_account_and_credit_role.user_request
    user_account = user_with_account_and_credit_role.user_account

    credit = api_manager.user_steps.credit_application(
        user_request,
        credit_application_valid
    )

    return UserWithCredit(user_request, user_account, credit)


@pytest.fixture
def user_with_credit_custom_amount(api_manager, user_with_account_and_credit_role,
                                   credit_application_with_amount) -> UserWithCredit:
    user_request = user_with_account_and_credit_role.user_request
    user_account = user_with_account_and_credit_role.user_account

    credit = api_manager.user_steps.credit_application(user_request, credit_application_with_amount)

    return UserWithCredit(user_request, user_account, credit)


@pytest.fixture
def user_with_two_accounts(api_manager, make_user_account) -> UserWithTwoAccount:
    user_request = RandomModelGenerator.generate(CreateUserRequest)
    api_manager.admin_steps.create_user_with_credit_role(user_request)

    first_account = api_manager.user_steps.create_account(user_request)
    second_account = api_manager.user_steps.create_account(user_request)

    return UserWithTwoAccount(user_request, first_account, second_account)


@pytest.fixture
def user_with_two_accounts_and_credit(api_manager, user_with_account_and_credit_role,
                                      credit_application_valid) -> UserWithTwoAccount:
    first_account = user_with_account_and_credit_role.user_account
    second_account = api_manager.user_steps.create_account(user_with_account_and_credit_role.user_request)

    api_manager.user_steps.credit_application(user_with_account_and_credit_role.user_request, credit_application_valid)

    return UserWithTwoAccount(user_with_account_and_credit_role.user_request, first_account, second_account)


@pytest.fixture
def user_with_account_and_credit_role(api_manager, make_user_account) -> UserWithAccount:
    user_request = RandomModelGenerator.generate(CreateUserRequest)
    api_manager.admin_steps.create_user_with_credit_role(user_request)

    user_account = make_user_account(user_request=user_request)

    return UserWithAccount(user_request, user_account)


@pytest.fixture
def make_user_request(api_manager) -> Callable:
    def user_request_factory():
        user_request = RandomModelGenerator.generate(CreateUserRequest)
        api_manager.admin_steps.create_user(user_request)
        return user_request

    return user_request_factory


@pytest.fixture
def make_user_account(api_manager) -> Callable:
    def user_account_factory(user_request: CreateUserRequest, initial_balance: int = 0):
        user_account = api_manager.user_steps.create_account(user_request)
        if initial_balance > 0:
            response = api_manager.user_steps.replenish_deposit(
                user_request,
                DepositRequest(account_id=user_account.id, amount=initial_balance))
            user_account.balance = response.balance
        return user_account

    return user_account_factory

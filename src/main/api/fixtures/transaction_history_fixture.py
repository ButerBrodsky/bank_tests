import pytest


@pytest.fixture
def deposit_transaction_assert(api_manager, user_with_account, deposit_request_valid, get_last_transaction):
    def deposit_transaction_assert():
        user_request = user_with_account.user_request
        user_account_id = user_with_account.user_account.id

        last_transaction = get_last_transaction(user_request, user_account_id)

        assert last_transaction.type == "deposit"
        assert last_transaction.amount == deposit_request_valid.amount
        assert last_transaction.to_account_id == user_account_id

    return deposit_transaction_assert


@pytest.fixture
def credit_application_transaction_assert(api_manager, user_with_account_and_credit_role, credit_application_valid,
                                          get_last_transaction):
    def credit_application_transaction_assert():
        user_request = user_with_account_and_credit_role.user_request
        user_account_id = user_with_account_and_credit_role.user_account.id

        last_transaction = get_last_transaction(user_request, user_account_id)

        assert last_transaction.type == "credit_issuance"
        assert last_transaction.amount == credit_application_valid.amount
        assert last_transaction.to_account_id == user_account_id

    return credit_application_transaction_assert


@pytest.fixture
def credit_repay_transaction_assert(api_manager, user_with_credit, credit_repay_valid, get_last_transaction):
    def credit_repay_transaction_assert():
        user_request = user_with_credit.user_request
        user_account_id = user_with_credit.user_account.id

        last_transaction = get_last_transaction(user_request, user_account_id)

        assert last_transaction.type == "credit_issuance"
        assert last_transaction.amount == credit_repay_valid.amount
        assert last_transaction.to_account_id == user_account_id

    return credit_repay_transaction_assert


@pytest.fixture
def transfer_transaction_assert(api_manager, user_with_credit, credit_repay_valid, get_last_transaction):
    def transfer_transaction_assert():
        user_request = user_with_credit.user_request
        user_account_id = user_with_credit.user_account.id

        last_transaction = get_last_transaction(user_request, user_account_id)

        assert last_transaction.type == "credit_issuance"
        assert last_transaction.amount == credit_repay_valid.amount
        assert last_transaction.to_account_id == user_account_id

    return transfer_transaction_assert


@pytest.fixture
def get_last_transaction(api_manager):
    def get_last_transaction(user_request, user_account_id):
        user_request = user_request
        user_account_id = user_account_id

        transactions = api_manager.user_steps.transaction_history(
            user_request,
            user_account_id)

        last_transaction = transactions.transactions[-1]
        return last_transaction

    return get_last_transaction

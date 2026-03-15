import pytest


@pytest.mark.api
class TestDeposit:
    def test_deposit_valid(self, api_manager, user_with_account, deposit_request_valid, deposit_transaction_assert):
        response = api_manager.user_steps.replenish_deposit(
            user_with_account.user_request,
            deposit_request_valid
        )

        assert response.balance == 1000
        assert response.id == user_with_account.user_account.id
        deposit_transaction_assert()

    @pytest.mark.parametrize(
        "amount",
        [-1000, 499, 10001]
    )
    def test_deposit_invalid_amount(self, api_manager, user_with_account, deposit_request_with_amount, amount):
        api_manager.user_steps.replenish_deposit_bad_request(
            user_with_account.user_request,
            deposit_request_with_amount
        )

    def test_deposit_invalid_account(self, api_manager, user_with_account, deposit_request_invalid_account):
        api_manager.user_steps.replenish_deposit_not_found(
            user_with_account.user_request,
            deposit_request_invalid_account
        )

    def test_deposit_user_not_authorized(self, api_manager, deposit_request_valid):
        api_manager.user_steps.replenish_deposit_unauthorized(
            deposit_request_valid
        )

    def test_deposit_admin_dont_have_access(self, api_manager, deposit_request_valid):
        api_manager.user_steps.replenish_deposit_forbidden_as_admin(
            deposit_request_valid
        )

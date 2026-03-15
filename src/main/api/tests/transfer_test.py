import pytest


@pytest.mark.api
class TestTransfer:
    def test_transfer_success(self, api_manager, transfer_context_valid, transfer_request_valid,
                              transfer_transaction_assert):
        response = api_manager.user_steps.transfer_deposit(
            transfer_context_valid.sender_user_request,
            transfer_request_valid
        )

        assert response.from_account_id_balance == transfer_context_valid.sender_account.balance - transfer_request_valid.amount
        assert response.from_account_id == transfer_context_valid.sender_account.id
        assert response.to_account_id == transfer_context_valid.receiver_account.id
        transfer_transaction_assert()

    def test_transfer_between_user_accounts_success(self, api_manager, transfer_context_same_user_valid,
                                                    transfer_request_same_user_valid, transfer_transaction_assert):
        response = api_manager.user_steps.transfer_deposit(
            transfer_context_same_user_valid.sender_user_request,
            transfer_request_same_user_valid
        )

        assert response.from_account_id_balance == transfer_context_same_user_valid.sender_account.balance - transfer_request_same_user_valid.amount
        assert response.from_account_id == transfer_context_same_user_valid.sender_account.id
        assert response.to_account_id == transfer_context_same_user_valid.receiver_account.id
        transfer_transaction_assert()

    @pytest.mark.parametrize("amount", [-100, 0, 499])
    def test_transfer_invalid_amount(self, api_manager, transfer_context_valid, transfer_request_with_amount, amount):
        api_manager.user_steps.transfer_deposit_bad_request(
            transfer_context_valid.sender_user_request,
            transfer_request_with_amount
        )

    @pytest.mark.parametrize("amount", [5001])
    def test_transfer_fails_when_insufficient_funds(self, api_manager, transfer_context_valid,
                                                    transfer_request_with_amount, amount):
        api_manager.user_steps.transfer_deposit_unprocessable(
            transfer_context_valid.sender_user_request,
            transfer_request_with_amount
        )

    def test_transfer_fails_when_account_does_not_exist(self, api_manager, transfer_context_valid,
                                                        transfer_request_invalid_account):
        api_manager.user_steps.transfer_deposit_not_found(
            transfer_context_valid.sender_user_request,
            transfer_request_invalid_account
        )

    def test_transfer_unauthorized(self, api_manager, transfer_request_valid):
        api_manager.user_steps.transfer_deposit_unauthorized(
            transfer_request_valid
        )

    def test_transfer_denied_for_admin(self, api_manager, transfer_request_valid):
        api_manager.user_steps.transfer_deposit_forbidden_as_admin(
            transfer_request_valid
        )

    def test_transfer_denied_without_account_ownership(self, api_manager, user_request, transfer_request_valid):
        api_manager.user_steps.transfer_deposit_not_found(
            user_request,
            transfer_request_valid
        )

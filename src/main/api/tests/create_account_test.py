import pytest


@pytest.mark.api
class TestCreateAccount:
    def test_create_account_success(self, api_manager, user_request):
        response = api_manager.user_steps.create_account(user_request)
        assert response.balance == 0

    def test_create_two_accounts_success(self, api_manager, user_request):
        api_manager.user_steps.create_account(user_request)
        api_manager.user_steps.create_account(user_request)

    def test_create_three_accounts_error(self, api_manager, user_request):
        api_manager.user_steps.create_account(user_request)
        api_manager.user_steps.create_account(user_request)

        api_manager.user_steps.create_account_conflict(user_request)

import allure
import pytest

from src.main.api.foundation.asserts import Asserts


@pytest.mark.api
class TestCreateAccount:

    @allure.title("Успешное создание счета")
    def test_create_account_success(self, api_manager, user_request):
        response = api_manager.user_steps.create_account(user_request)
        balance = response.balance
        Asserts.zero_balance(balance)

    @allure.title("Успешное создание двух счетов")
    def test_create_two_accounts_success(self, api_manager, user_request):
        api_manager.user_steps.create_account(user_request)
        api_manager.user_steps.create_account(user_request)


    @allure.title("Ошибка при создании третьего счета")
    @allure.description("По требованиям создание более двух счетов невозможно")
    def test_create_three_accounts_error(self, api_manager, user_request):
        api_manager.user_steps.create_account(user_request)
        api_manager.user_steps.create_account(user_request)

        api_manager.user_steps.create_account_conflict(user_request)

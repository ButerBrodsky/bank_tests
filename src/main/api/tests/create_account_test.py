import allure
import pytest
from sqlalchemy.orm import Session

from src.main.api.foundation.asserts.proxy import asserts
from src.main.api.db.crud.acccount_crud import AccountCrudDB as Account

@pytest.mark.api
class TestCreateAccount:

    @allure.title("Успешное создание счета")
    def test_create_account_success(self, api_manager, user_request, db_session: Session):
        response = api_manager.user_steps.create_account(user_request)
        asserts.zero_balance(response)

        account_from_db = Account.get_account_by_id(db_session, response.id)
        assert account_from_db.id == response.id, "Аккаунт не был создан"
        assert account_from_db.balance is not None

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

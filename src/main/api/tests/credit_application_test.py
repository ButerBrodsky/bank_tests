import allure
import pytest
from src.main.api.foundation.asserts.proxy import asserts

@pytest.mark.api
class TestCreditApplication:
    @allure.title("Успешное оформление кредита")
    def test_credit_application_valid(self, api_manager, user_with_account_and_credit_role, credit_application_valid,
                                      credit_application_transaction_assert):
        response = api_manager.user_steps.credit_application(
            user_with_account_and_credit_role.user_request,
            credit_application_valid
        )

        asserts.id_is(response, user_with_account_and_credit_role.user_account.id)
        asserts.amount_is(response, credit_application_valid.amount)
        asserts.term_months_is(response, credit_application_valid.term_months)
        asserts.balance_is(response, credit_application_valid.amount)
        credit_application_transaction_assert()

    @pytest.mark.parametrize("amount", [-1000, 1000, 15100])
    @allure.title("Ошибка при оформлении кредита: неверная сумма")
    def test_credit_application_invalid_amount(
            self, api_manager, user_with_account_and_credit_role, credit_application_with_amount, amount):
        api_manager.user_steps.credit_application_bad_request(
            user_with_account_and_credit_role.user_request,
            credit_application_with_amount
        )

    @pytest.mark.parametrize("term_months", [-1, 0, 72])
    @allure.title("Ошибка при оформлении кредита: неверный срок")
    def test_credit_application_invalid_term_months(
            self, api_manager, user_with_account_and_credit_role, credit_application_with_term_months, term_months):
        api_manager.user_steps.credit_application_bad_request(
            user_with_account_and_credit_role.user_request,
            credit_application_with_term_months
        )

    @allure.title("Отказ в кредитовании при уже существующем кредите")
    def test_credit_application_denied_when_user_already_has_credit(self, api_manager, user_with_credit,
                                                                    credit_application_valid):
        api_manager.user_steps.credit_application_not_found(
            user_with_credit.user_request,
            credit_application_valid
        )

    @allure.title("Отказ в кредитовании на втором счете при уже существующем кредите")
    def test_credit_application_denied_when_user_already_has_credit_on_second_account(
            self, api_manager, user_with_two_accounts_and_credit, credit_application_valid):
        api_manager.user_steps.credit_application_not_found(
            user_with_two_accounts_and_credit.user_request,
            credit_application_valid
        )

    @allure.title("Ошибка при оформлении кредита: неверный счет")
    def test_credit_application_invalid_account(self, api_manager, user_with_credit,
                                                credit_application_with_invalid_account):
        api_manager.user_steps.credit_application_not_found(
            user_with_credit.user_request,
            credit_application_with_invalid_account
        )

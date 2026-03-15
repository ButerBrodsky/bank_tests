import allure
import pytest


@pytest.mark.api
class TestCreditRepay:
    @allure.title("Успешное погашение кредита")
    def test_credit_repay_valid(self, api_manager, user_with_credit, credit_repay_valid, credit_repay_transaction_assert):
        response = api_manager.user_steps.credit_repay(
            user_with_credit.user_request,
            credit_repay_valid
        )

        assert response.credit_id == credit_repay_valid.credit_id
        assert response.amount_deposited == credit_repay_valid.amount
        credit_repay_transaction_assert()

    @pytest.mark.parametrize("amount", [10000])
    @allure.title("Ошибка при частичном погашении кредита")
    def test_credit_repay_split(self, api_manager, user_with_credit_custom_amount, credit_repay_half_amount, amount):
        api_manager.user_steps.credit_repay_unprocessable(
            user_with_credit_custom_amount.user_request,
            credit_repay_half_amount
        )

    @pytest.mark.parametrize("amount", [4999, 15001])
    @allure.title("Ошибка погашения кредита: неверная сумма")
    def test_credit_repay_invalid_amount(self, api_manager, user_with_credit, credit_repay_with_amount, amount):
        api_manager.user_steps.credit_repay_unprocessable(
            user_with_credit.user_request,
            credit_repay_with_amount
        )
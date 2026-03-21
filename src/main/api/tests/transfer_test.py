import allure
import pytest

from src.main.api.foundation.asserts.proxy import asserts


@pytest.mark.api
class TestTransfer:
    @allure.title("Успешный перевод между счетами")
    def test_transfer_success(self, api_manager, transfer_context_valid, transfer_request_valid,
                              get_last_transaction):
        response = api_manager.user_steps.transfer_deposit(
            transfer_context_valid.sender_user_request,
            transfer_request_valid
        )

        assert response.from_account_id_balance == transfer_context_valid.sender_account.balance - transfer_request_valid.amount
        assert response.from_account_id == transfer_context_valid.sender_account.id
        assert response.to_account_id == transfer_context_valid.receiver_account.id
        txn = get_last_transaction(
            transfer_context_valid.receiver_user_request,
            transfer_context_valid.receiver_account.id
        )
        asserts.type_is(txn, "transfer_in")
        asserts.amount_is(txn, transfer_request_valid.amount)
        asserts.to_account_id_is(txn, transfer_context_valid.receiver_account.id)

    @allure.title("Успешный перевод между счетами одного пользователя")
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
    @allure.title("Ошибка перевода: неверная сумма")
    def test_transfer_invalid_amount(self, api_manager, transfer_context_valid, transfer_request_with_amount, amount):
        api_manager.user_steps.transfer_deposit_bad_request(
            transfer_context_valid.sender_user_request,
            transfer_request_with_amount
        )

    @pytest.mark.parametrize("amount", [5001])
    @allure.title("Ошибка перевода: недостаточно средств")
    def test_transfer_fails_when_insufficient_funds(self, api_manager, transfer_context_valid,
                                                    transfer_request_with_amount, amount):
        api_manager.user_steps.transfer_deposit_unprocessable(
            transfer_context_valid.sender_user_request,
            transfer_request_with_amount
        )

    @allure.title("Ошибка перевода: счет не найден")
    def test_transfer_fails_when_account_does_not_exist(self, api_manager, transfer_context_valid,
                                                        transfer_request_invalid_account):
        api_manager.user_steps.transfer_deposit_not_found(
            transfer_context_valid.sender_user_request,
            transfer_request_invalid_account
        )

    @allure.title("Ошибка перевода: пользователь не авторизован")
    def test_transfer_unauthorized(self, api_manager, transfer_request_valid):
        api_manager.user_steps.transfer_deposit_unauthorized(
            transfer_request_valid
        )

    @allure.title("Отказ в переводе для администратора")
    def test_transfer_denied_for_admin(self, api_manager, transfer_request_valid):
        api_manager.user_steps.transfer_deposit_forbidden_as_admin(
            transfer_request_valid
        )

    @allure.title("Отказ в переводе: нет прав на счет")
    def test_transfer_denied_without_account_ownership(self, api_manager, user_request, transfer_request_valid):
        api_manager.user_steps.transfer_deposit_not_found(
            user_request,
            transfer_request_valid
        )

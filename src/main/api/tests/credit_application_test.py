import pytest


@pytest.mark.api
class TestCreditApplication:
    def test_credit_application_valid(self, api_manager, user_with_account_and_credit_role, credit_application_valid,
                                      credit_application_transaction_assert):
        response = api_manager.user_steps.credit_application(
            user_with_account_and_credit_role.user_request,
            credit_application_valid
        )

        assert response.id == user_with_account_and_credit_role.user_account.id
        assert response.amount == credit_application_valid.amount
        assert response.term_months == credit_application_valid.term_months
        assert response.balance == credit_application_valid.amount
        credit_application_transaction_assert()

    @pytest.mark.parametrize("amount", [-1000, 1000, 15100])
    def test_credit_application_invalid_amount(
            self, api_manager, user_with_account_and_credit_role, credit_application_with_amount, amount):
        api_manager.user_steps.credit_application_bad_request(
            user_with_account_and_credit_role.user_request,
            credit_application_with_amount
        )

    @pytest.mark.parametrize("term_months", [-1, 0, 72])
    def test_credit_application_invalid_term_months(
            self, api_manager, user_with_account_and_credit_role, credit_application_with_term_months, term_months):
        api_manager.user_steps.credit_application_bad_request(
            user_with_account_and_credit_role.user_request,
            credit_application_with_term_months
        )

    def test_credit_application_denied_when_user_already_has_credit(self, api_manager, user_with_credit,
                                                                    credit_application_valid):
        api_manager.user_steps.credit_application_not_found(
            user_with_credit.user_request,
            credit_application_valid
        )

    def test_credit_application_denied_when_user_already_has_credit_on_second_account(
            self, api_manager, user_with_two_accounts_and_credit, credit_application_valid):
        api_manager.user_steps.credit_application_not_found(
            user_with_two_accounts_and_credit.user_request,
            credit_application_valid
        )

    def test_credit_application_invalid_account(self, api_manager, user_with_credit,
                                                credit_application_with_invalid_account):
        api_manager.user_steps.credit_application_not_found(
            user_with_credit.user_request,
            credit_application_with_invalid_account
        )

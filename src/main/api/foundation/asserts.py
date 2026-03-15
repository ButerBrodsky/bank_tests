

class CreditApplicationAssertion:
    def __init__(self, response: object):
        self._response = response

    def id_is(self, account_id: int) -> "CreditApplicationAssertion":
        assert self._response.id == account_id
        return self

    def amount_is(self, amount: int) -> "CreditApplicationAssertion":
        assert self._response.amount == amount
        return self

    def term_months_is(self, term_months: int) -> "CreditApplicationAssertion":
        assert self._response.term_months == term_months
        return self

    def balance_is(self, balance: int) -> "CreditApplicationAssertion":
        assert self._response.balance == balance
        return self


class TransactionAssertion:
    def __init__(self, transaction: object):
        self._transaction = transaction

    def type_is(self, txn_type: str) -> "TransactionAssertion":
        assert self._transaction.type == txn_type
        return self

    def amount_is(self, amount: int) -> "TransactionAssertion":
        assert self._transaction.amount == amount
        return self

    def to_account_id_is(self, account_id: int) -> "TransactionAssertion":
        assert self._transaction.to_account_id == account_id
        return self


class UserAssertion:
    def __init__(self, response: object):
        self._response = response

    def username_is(self, username: str) -> "UserAssertion":
        assert self._response.username == username
        return self

    def role_is(self, role: object) -> "UserAssertion":
        assert self._response.role == role
        return self


class AccountAssertion:
    def __init__(self, account: object):
        self._account = account

    def balance_is(self, balance: int) -> "AccountAssertion":
        assert self._account.balance == balance
        return self


class Asserts:
    @staticmethod
    def user(response: object) -> UserAssertion:
        return UserAssertion(response)

    @staticmethod
    def credit_application(response: object) -> CreditApplicationAssertion:
        return CreditApplicationAssertion(response)

    @staticmethod
    def transaction(transaction: object) -> TransactionAssertion:
        return TransactionAssertion(transaction)

    @staticmethod
    def account(account: object) -> AccountAssertion:
        return AccountAssertion(account)

    # backward compatible helper
    @staticmethod
    def zero_balance(balance: int) -> None:
        assert balance == 0



class CreditApplicationAsserts:
    def __init__(self, response: object):
        self._response = response

    def id_is(self, account_id: int) -> "CreditApplicationAsserts":
        assert self._response.id == account_id
        return self

    def amount_is(self, amount: int) -> "CreditApplicationAsserts":
        assert self._response.amount == amount
        return self

    def term_months_is(self, term_months: int) -> "CreditApplicationAsserts":
        assert self._response.term_months == term_months
        return self

    def balance_is(self, balance: int) -> "CreditApplicationAsserts":
        assert self._response.balance == balance
        return self


class Asserts:
    def __init__(self, response: object | None = None):
        self._response = response

    @classmethod
    def user(cls, response: object) -> "Asserts":
        return cls(response)

    def username_is(self, username: str) -> "Asserts":
        assert self._response is not None
        assert self._response.username == username
        return self

    def role_is(self, role: object) -> "Asserts":
        assert self._response is not None
        assert self._response.role == role
        return self

    @staticmethod
    def zero_balance(balance: int) -> None:
        assert balance == 0

    @staticmethod
    def credit_application(response: object) -> CreditApplicationAsserts:
        return CreditApplicationAsserts(response)

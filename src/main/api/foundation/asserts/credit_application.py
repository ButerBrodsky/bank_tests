from __future__ import annotations

from typing import Any

from src.main.api.foundation.asserts.base_assertion import BaseAssertion


class CreditApplicationAssertion(BaseAssertion):
    def __init__(self, response: object):
        super().__init__(response, name="CreditApplicationResponse")

    def id_is(self, account_id: int) -> "CreditApplicationAssertion":
        return self._assert_equal("id", account_id)

    def amount_is(self, amount: int) -> "CreditApplicationAssertion":
        return self._assert_equal("amount", amount)

    def term_months_is(self, term_months: int) -> "CreditApplicationAssertion":
        return self._assert_equal("term_months", term_months)

    def balance_is(self, balance: int) -> "CreditApplicationAssertion":
        return self._assert_equal("balance", balance)

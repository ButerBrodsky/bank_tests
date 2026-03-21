from __future__ import annotations

from src.main.api.foundation.asserts.base_assertion import BaseAssertion


class AccountAssertion(BaseAssertion):
    def __init__(self, account: object):
        super().__init__(account, name="Account")

    def balance_is(self, balance: int) -> "AccountAssertion":
        return self._assert_equal("balance", balance)

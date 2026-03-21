from __future__ import annotations

from src.main.api.foundation.asserts.base_assertion import BaseAssertion


class TransactionAssertion(BaseAssertion):
    def __init__(self, transaction: object):
        super().__init__(transaction, name="Transaction")

    def type_is(self, txn_type: str) -> "TransactionAssertion":
        return self._assert_equal("type", txn_type)

    def amount_is(self, amount: int) -> "TransactionAssertion":
        return self._assert_equal("amount", amount)

    def to_account_id_is(self, account_id: int) -> "TransactionAssertion":
        return self._assert_equal("to_account_id", account_id)

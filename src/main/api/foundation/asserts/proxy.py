from __future__ import annotations

from typing import Any

from src.main.api.foundation.asserts.account import AccountAssertion
from src.main.api.foundation.asserts.credit_application import CreditApplicationAssertion
from src.main.api.foundation.asserts.transaction import TransactionAssertion
from src.main.api.foundation.asserts.user import UserAssertion


class AssertionProxy:
    def __init__(self, actual: Any, kind: str | None = None):
        self._actual = actual
        self._delegate = self._resolve_delegate(actual, kind)

    def _resolve_delegate(self, actual: Any, kind: str | None = None):
        if kind:
            kind = kind.lower().strip()
            if kind in ("transaction", "txn"):
                return TransactionAssertion(actual)
            if kind in ("user", "usr"):
                return UserAssertion(actual)
            if kind in ("account", "acc"):
                return AccountAssertion(actual)
            if kind in ("credit", "credit_application", "creditapp"):
                return CreditApplicationAssertion(actual)

            raise TypeError(f"Unknown assertion kind: {kind}")

        if hasattr(actual, "term_months") and hasattr(actual, "balance"):
            return CreditApplicationAssertion(actual)

        if hasattr(actual, "type") and hasattr(actual, "amount") and hasattr(actual, "to_account_id"):
            return TransactionAssertion(actual)

        if hasattr(actual, "username") and hasattr(actual, "role"):
            return UserAssertion(actual)

        if hasattr(actual, "balance"):
            return AccountAssertion(actual)

        raise TypeError(
            f"Unable to map object to an assertion helper: {type(actual).__name__}"
        )

    def __getattr__(self, item: str):
        return getattr(self._delegate, item)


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


class AssertsProxy:
    def __getattr__(self, name: str):
        def _call(actual: Any, *args: Any, **kwargs: Any):
            return getattr(AssertionProxy(actual), name)(*args, **kwargs)

        return _call

    def zero_balance(self, actual: Any):
        return AssertionProxy(actual).balance_is(0)


asserts = AssertsProxy()

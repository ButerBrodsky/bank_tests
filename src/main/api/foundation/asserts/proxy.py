from __future__ import annotations

from typing import Any

from src.main.api.foundation.asserts.account import AccountAssertion
from src.main.api.foundation.asserts.credit_application import CreditApplicationAssertion
from src.main.api.foundation.asserts.transaction import TransactionAssertion
from src.main.api.foundation.asserts.user import UserAssertion


class Asserts:
    @staticmethod
    def type_is(transaction: object, txn_type: str):
        return TransactionAssertion(transaction).type_is(txn_type)

    @staticmethod
    def amount_is(transaction: object, amount: int):
        return TransactionAssertion(transaction).amount_is(amount)

    @staticmethod
    def to_account_id_is(transaction: object, account_id: int):
        return TransactionAssertion(transaction).to_account_id_is(account_id)

    @staticmethod
    def username_is(user: object, username: str):
        return UserAssertion(user).username_is(username)

    @staticmethod
    def role_is(user: object, role: object):
        return UserAssertion(user).role_is(role)

    @staticmethod
    def balance_is(account: object, balance: int):
        return AccountAssertion(account).balance_is(balance)

    @staticmethod
    def zero_balance(account: object):
        return AccountAssertion(account).balance_is(0)

    @staticmethod
    def id_is(response: object, id_value: int):
        return CreditApplicationAssertion(response).id_is(id_value)

    @staticmethod
    def term_months_is(response: object, term_months: int):
        return CreditApplicationAssertion(response).term_months_is(term_months)


asserts = Asserts()

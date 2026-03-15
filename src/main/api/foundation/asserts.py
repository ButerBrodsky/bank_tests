import pytest


class Asserts:
    @staticmethod
    def zero_balance(balance: int) -> None:
        assert balance == 0

    @staticmethod
    def user_is(response: object, username: str, role: object) -> None:
        assert response.username == username
        assert response.role == role

    @staticmethod
    def role_is(actual_role: object, expected_role: object) -> None:
        assert actual_role == expected_role

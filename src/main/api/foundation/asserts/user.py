from __future__ import annotations

from src.main.api.foundation.asserts.base_assertion import BaseAssertion


class UserAssertion(BaseAssertion):
    def __init__(self, response: object):
        super().__init__(response, name="User")

    def username_is(self, username: str) -> "UserAssertion":
        return self._assert_equal("username", username)

    def role_is(self, role: object) -> "UserAssertion":
        return self._assert_equal("role", role)

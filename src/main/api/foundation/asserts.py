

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

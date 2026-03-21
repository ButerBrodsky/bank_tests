from __future__ import annotations

from typing import Any


class BaseAssertion:
    def __init__(self, actual: Any, name: str | None = None):
        self._actual = actual
        self._name = name or actual.__class__.__name__

    def _assert_equal(self, field: str, expected: Any, actual: Any | None = None) -> "BaseAssertion":
        if actual is None:
            if isinstance(self._actual, dict):
                actual = self._actual.get(field)
            else:
                actual = getattr(self._actual, field, None)

        assert actual == expected, (
            f"{self._name}.{field} expected {expected!r}, got {actual!r}"
        )
        return self

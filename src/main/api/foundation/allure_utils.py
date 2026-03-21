import functools
import json
from typing import Any

import allure

from src.main.api.models.base_model import BaseModel


def _serialize(value: Any) -> Any:
    if isinstance(value, BaseModel):
        return value.model_dump(by_alias=True)

    if isinstance(value, dict):
        return {key: _serialize(item) for key, item in value.items()}

    if isinstance(value, (list, tuple)):
        return [_serialize(item) for item in value]

    return value


def _attach(name: str, payload: Any) -> None:
    allure.attach(
        json.dumps(_serialize(payload), indent=2, ensure_ascii=False, default=str),
        name,
        allure.attachment_type.JSON,
    )


def allure_attach(func):
    @functools.wraps(func)
    def wrapper(self, *args, **kwargs):
        if args or kwargs:
            _attach("Request", {"args": args, "kwargs": kwargs})

        response = func(self, *args, **kwargs)

        if isinstance(response, BaseModel):
            _attach("Response", response)
            return response

        if hasattr(response, "json") and callable(response.json):
            try:
                _attach("Response", response.json())
                return response
            except ValueError:
                pass

        allure.attach(
            str(getattr(response, "text", response)),
            "Response",
            allure.attachment_type.TEXT,
        )
        return response

    return wrapper

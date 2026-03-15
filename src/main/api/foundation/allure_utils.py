import functools
import json
from typing import Any

import allure

from src.main.api.models.base_model import BaseModel


def _to_json_serializable(obj: Any) -> Any:
    """Convert common objects to JSON serializable representations."""
    if isinstance(obj, BaseModel):
        return obj.model_dump(by_alias=True)

    if isinstance(obj, (str, int, float, bool, type(None))):
        return obj

    if isinstance(obj, dict):
        return {k: _to_json_serializable(v) for k, v in obj.items()}

    if isinstance(obj, list):
        return [_to_json_serializable(v) for v in obj]

    if hasattr(obj, "dict"):
        try:
            return obj.dict()
        except Exception:
            pass

    return str(obj)


def allure_attach(func):
    """Attach request and response to Allure report."""

    @functools.wraps(func)
    def wrapper(self, *args, **kwargs):
        request_info: dict[str, Any] = {}
        if args:
            request_info["args"] = [_to_json_serializable(a) for a in args]
        if kwargs:
            request_info["params"] = {k: _to_json_serializable(v) for k, v in kwargs.items()}

        try:
            allure.attach(json.dumps(request_info, indent=2), "Request", allure.attachment_type.JSON)
        except Exception:
            allure.attach(str(request_info), "Request", allure.attachment_type.TEXT)

        response = func(self, *args, **kwargs)

        try:
            body = response.json()
            allure.attach(json.dumps(body, indent=2), "Response", allure.attachment_type.JSON)
        except Exception:
            allure.attach(response.text or str(response.status_code), "Response", allure.attachment_type.TEXT)

        return response

    return wrapper

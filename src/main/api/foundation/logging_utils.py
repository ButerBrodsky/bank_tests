import functools
import json
import logging
from typing import Any

from src.main.api.models.base_model import BaseModel


_logger = None


def get_logger(name: str = "api") -> logging.Logger:
    global _logger
    if _logger is None:
        _logger = logging.getLogger(name)
        handler = logging.StreamHandler()
        handler.setFormatter(logging.Formatter("[%(asctime)s] %(levelname)s %(name)s: %(message)s"))
        _logger.addHandler(handler)
        _logger.setLevel(logging.DEBUG)
    return _logger


def _to_json_serializable(obj: Any) -> Any:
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


def logger(func):
    @functools.wraps(func)
    def wrapper(self, *args, **kwargs):
        logger = get_logger(self.__class__.__name__)

        method = func.__name__.upper()
        url = None
        if hasattr(self, "build_url"):
            if args and isinstance(args[0], (int, str)):
                url = self.build_url(args[0])
            else:
                url = self.build_url()

        request_info: dict[str, Any] = {"method": method, "url": url}
        if hasattr(self, "request_spec"):
            request_info["headers"] = self.request_spec
        if args:
            request_info["args"] = [_to_json_serializable(a) for a in args]
        if kwargs:
            request_info["kwargs"] = {k: _to_json_serializable(v) for k, v in kwargs.items()}

        logger.debug("API request", extra={"request": request_info})

        response = func(self, *args, **kwargs)

        response_info: dict[str, Any] = {
            "status_code": getattr(response, "status_code", None),
            "url": getattr(response, "url", None),
        }
        try:
            response_info["body"] = response.json()
        except Exception:
            response_info["body"] = response.text if hasattr(response, "text") else None

        logger.debug("API response", extra={"response": response_info})
        return response

    return wrapper

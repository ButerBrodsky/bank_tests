import functools
import logging
import os
from enum import Enum
from typing import Any

from src.main.api.models.base_model import BaseModel


_logger = None


class _ColorFormatter(logging.Formatter):
    COLORS = {
        "DEBUG": "\x1b[34m",
        "INFO": "\x1b[32m",
        "WARNING": "\x1b[33m",
        "ERROR": "\x1b[31m",
        "CRITICAL": "\x1b[35m",
    }
    REQUEST = "\x1b[34m"      # blue
    RESPONSE = "\x1b[36m"     # cyan
    RESET = "\x1b[0m"

    def format(self, record: logging.LogRecord) -> str:
        msg = super().format(record)
        raw = record.getMessage()

        # differentiate request/response logs even at the same level
        if record.levelname == "INFO":
            if raw.startswith("API request"):
                color = self.REQUEST
            elif raw.startswith("API response"):
                color = self.RESPONSE
            else:
                color = self.COLORS.get(record.levelname, "")
        else:
            color = self.COLORS.get(record.levelname, "")

        return f"{color}{msg}{self.RESET}"


def get_logger() -> logging.Logger:
    global _logger
    if _logger is None:
        _logger = logging.getLogger("api")
        handler = logging.StreamHandler()

        use_color = os.getenv("API_LOG_COLOR", "1") != "0"
        fmt = "[%(asctime)s] %(levelname)s %(message)s"
        handler.setFormatter(_ColorFormatter(fmt) if use_color else logging.Formatter(fmt))

        _logger.addHandler(handler)

        # Default level is INFO, but allow override via env var (e.g. API_LOG_LEVEL=DEBUG)
        level_name = os.getenv("API_LOG_LEVEL", "INFO").upper()
        try:
            level = getattr(logging, level_name)
        except AttributeError:
            level = logging.INFO
        _logger.setLevel(level)
    return _logger


def _truncate_long_string(value: str, max_len: int = 200) -> str:
    if len(value) <= max_len:
        return value
    return value[: max_len // 2] + "..." + value[-max_len // 2 :]


def _redact_token(value: str) -> str:
    # Redact bearer tokens in Authorization headers (common bearer token format)
    if isinstance(value, str) and value.startswith("Bearer "):
        token = value[len("Bearer ") :]
        if len(token) > 10:
            return "Bearer " + token[:10] + "...REDACTED"
        return "Bearer ...REDACTED"
    return value


def _to_json_serializable(obj: Any) -> Any:
    if isinstance(obj, BaseModel):
        return obj.model_dump(by_alias=True)

    if isinstance(obj, str):
        return _truncate_long_string(_redact_token(obj))

    if isinstance(obj, Enum):
        return obj.value

    if isinstance(obj, (int, float, bool, type(None))):
        return obj

    if isinstance(obj, dict):
        return {
            k: _to_json_serializable(v) if k.lower() != "authorization" else _redact_token(str(v))
            for k, v in obj.items()
        }

    if isinstance(obj, list):
        return [_to_json_serializable(v) for v in obj]

    if hasattr(obj, "dict"):
        try:
            return obj.dict()
        except Exception:
            pass

    return _truncate_long_string(str(obj))


def logger(func):
    @functools.wraps(func)
    def wrapper(self, *args, **kwargs):
        logger = get_logger()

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

        safe_request_info = _to_json_serializable(request_info)
        logger.info("API request: %s", safe_request_info)

        response = func(self, *args, **kwargs)

        response_info: dict[str, Any] = {
            "status_code": getattr(response, "status_code", None),
            "url": getattr(response, "url", None),
        }
        try:
            response_info["body"] = response.json()
        except Exception:
            response_info["body"] = response.text if hasattr(response, "text") else None

        safe_response_info = _to_json_serializable(response_info)
        logger.info("API response: %s", safe_response_info)
        return response

    return wrapper

from dataclasses import dataclass
from http import HTTPStatus
from typing import Callable, Type

import httpx
from pydantic import ValidationError

from src.main.api.foundation.endpoint import Endpoint
from src.main.api.models.base_model import BaseModel

@dataclass
class ApiResponse:
    def __init__(self, response: httpx.Response, endpoint: Endpoint):
        self.response = response
        self.response_body = response.json()
        self.endpoint = endpoint

    def status(self, expected: int) -> "ApiResponse":
        if self.response.status_code != expected:
            raise AssertionError(
                f"Expected status {expected}, got {self.response.status_code}\n"
            )
        return self

    def ok(self) -> "ApiResponse":
        if not HTTPStatus.OK <= self.response.status_code < HTTPStatus.MULTIPLE_CHOICES:
            raise AssertionError(
                f"Request failed: {self.response.status_code}\n"
                f"Response: {self.response.text}\n"
            )
        return self

    def validate(self, validator: Callable[[httpx.Response], None]) -> "ApiResponse":
        validator(self.response)
        return self

    def as_model(self, model: Type[BaseModel]) -> BaseModel:
        data = self.response.json()
        try:
            return model.model_validate(data)
        except ValidationError as e:
            raise AssertionError(
                f"Pydantic validation failed for {model.__name__}\n"
                f"JSON: {data}\n"
                f"Errors: {e}"
            ) from e
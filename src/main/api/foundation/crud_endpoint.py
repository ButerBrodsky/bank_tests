from typing import Protocol, Optional

import httpx

from src.main.api.models.base_model import BaseModel


class CrudEndpoint(Protocol):
    def post(self, model: Optional[BaseModel]) -> BaseModel | httpx.Response: ...

    def get(self, user_id: int) -> BaseModel | httpx.Response: ...

    def delete(self, user_id: int) -> BaseModel | httpx.Response: ...

    def put(self, user_id: int) -> BaseModel | httpx.Response: ...

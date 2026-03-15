from __future__ import annotations

import httpx
from typing import Any, Dict, Iterable, Optional, Union


class Requester:
    def __init__(self, base_url: str, headers: Optional[Dict[str, str]] = None, timeout: int = 10):
        self._client = httpx.Client(base_url=base_url, timeout=timeout)
        self.base_url = base_url
        self.headers = headers or {"Content-Type": "application/json"}

    def post(
        self,
        url: str,
        json: Any = None,
        expected_status: Union[int, Iterable[int]] = 200,
    ) -> httpx.Response:
        response = self._client.post(url, json=json, headers=self.headers)
        self._validate_response(response, expected_status)
        return response

    def get(
        self,
        url: str,
        params: Optional[Dict[str, Any]] = None,
        expected_status: Union[int, Iterable[int]] = 200,
    ) -> httpx.Response:
        response = self._client.get(url, params=params, headers=self.headers)
        self._validate_response(response, expected_status)
        return response

    def delete(
        self,
        url: str,
        expected_status: Union[int, Iterable[int]] = 200,
    ) -> httpx.Response:
        response = self._client.delete(url, headers=self.headers)
        self._validate_response(response, expected_status)
        return response

    def _validate_response(
        self, response: httpx.Response, expected_status: Union[int, Iterable[int]]
    ) -> None:
        expected_statuses = (
            list(expected_status) if isinstance(expected_status, Iterable) and not isinstance(expected_status, (str, bytes))
            else [expected_status]
        )

        if response.status_code not in expected_statuses:
            raise AssertionError(
                f"Expected status {expected_statuses} but got {response.status_code} for {response.url}\n"
                f"Response body: {response.text}"
            )

        if response.content:
            try:
                response.json()
            except ValueError:
                raise AssertionError(f"Response is not valid JSON: {response.text}")

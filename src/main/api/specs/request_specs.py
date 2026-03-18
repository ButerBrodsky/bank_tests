from http import HTTPStatus

import httpx

from src.main.api.configs.config import Config
from src.main.api.foundation.endpoint import Endpoint
from src.main.api.models.request_dto.login_user_request import LoginUserRequest
from src.main.api.models.response_dto.login_user_response import LoginUserResponse


class RequestSpecs:
    @staticmethod
    def base_headers():
        return {
            "Content-Type": "application/json",
            "accept": "application/json"
        }

    @staticmethod
    def auth_headers(username: str, password: str):
        request = LoginUserRequest(username=username, password=password)
        response = httpx.post(
            f"{Config().backend_url}{Endpoint.LOGIN_USER.value.url}",
            json=request.model_dump(),
            headers=RequestSpecs.base_headers(),
        )
        if response.status_code == HTTPStatus.OK:
            response_data = LoginUserResponse(**response.json())
            headers = RequestSpecs.base_headers()
            headers["Authorization"] = f"Bearer {response_data.token}"
            return headers

        raise Exception("Failed to login")

    @staticmethod
    def unauth_headers():
        return RequestSpecs.base_headers()

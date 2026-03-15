from __future__ import annotations

from src.main.api.foundation.requesters.validate_crud_requester import ValidateCrudRequester
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.create_user_response import CreateUserResponse
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.foundation.endpoint import Endpoint


class CreateUserRequester:
    def __init__(self, auth_username: str, auth_password: str):
        self._requester = ValidateCrudRequester(
            request_spec=RequestSpecs.auth_headers(username=auth_username, password=auth_password),
            endpoint=Endpoint.ADMIN_CREATE_USER,
            response_spec=ResponseSpecs.request_ok(),
        )

    def post(self, request: CreateUserRequest) -> CreateUserResponse:
        return self._requester.post(request)

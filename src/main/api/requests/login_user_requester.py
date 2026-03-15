from __future__ import annotations

from src.main.api.foundation.requesters.validate_crud_requester import ValidateCrudRequester
from src.main.api.models.login_user_request import LoginUserRequest
from src.main.api.models.login_user_response import LoginUserResponse
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.foundation.endpoint import Endpoint


class LoginUserRequester:
    def __init__(self):
        self._requester = ValidateCrudRequester(
            request_spec=RequestSpecs.unauth_headers(),
            endpoint=Endpoint.LOGIN_USER,
            response_spec=ResponseSpecs.request_ok(),
        )

    def post(self, request: LoginUserRequest) -> LoginUserResponse:
        return self._requester.post(request)

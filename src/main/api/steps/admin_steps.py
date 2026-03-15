from src.main.api.foundation.endpoint import Endpoint
from src.main.api.foundation.requesters.crud_requester import CrudClient
from src.main.api.foundation.requesters.validate_crud_requester import ValidatedCrudClient
from src.main.api.models.request_dto.create_user_request import CreateUserRequest
from src.main.api.models.request_dto.login_user_request import LoginUserRequest
from src.main.api.models.user_role import UserRole
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.steps.base_steps import BaseSteps


class AdminSteps(BaseSteps):
    def create_user(self, create_user_request: CreateUserRequest):
        response = ValidatedCrudClient(
            RequestSpecs.auth_headers(username="admin", password="123456"),
            Endpoint.ADMIN_CREATE_USER,
            ResponseSpecs.request_ok()
        ).post(create_user_request)

        self.created_obj.append(response)
        return response

    def create_user_with_credit_role(self, create_user_request: CreateUserRequest):
        create_user_request.role = UserRole.CREDIT_SECRET
        return self.create_user(create_user_request)

    def create_invalid_user(self, create_user_request: CreateUserRequest):
        return CrudClient(
            RequestSpecs.auth_headers(username="admin", password="123456"),
            Endpoint.ADMIN_CREATE_USER,
            ResponseSpecs.request_bad()
        ).post(create_user_request)

    def delete_user(self, user_id: int):
        CrudClient(
            RequestSpecs.auth_headers(username="admin", password="123456"),
            Endpoint.ADMIN_DELETE_USER,
            ResponseSpecs.request_ok()
        ).delete(user_id)

    def login_user(self, login_user_request: LoginUserRequest):
        response = ValidatedCrudClient(
            RequestSpecs.unauth_headers(),
            Endpoint.LOGIN_USER,
            ResponseSpecs.request_ok()
        ).post(login_user_request)

        return response
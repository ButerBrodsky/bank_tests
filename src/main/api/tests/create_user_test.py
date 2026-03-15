import pytest

from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.request_dto.create_user_request import CreateUserRequest
from src.main.api.models.user_role import UserRole

@pytest.mark.api
class TestCreateUser:
    @pytest.mark.parametrize(
        "user_request",
        [RandomModelGenerator.generate(CreateUserRequest)]
    )
    def test_create_user_valid(self, api_manager, user_request):
        response = api_manager.admin_steps.create_user(user_request)

        assert user_request.username == response.username
        assert user_request.role == response.role

    @pytest.mark.parametrize(
        "username",
        ["абв", "Ab", "Alnfkjdasaytrbfh", "Abv!"]
    )
    def test_create_user_invalid_username(self, username, api_manager):
        create_user_request = CreateUserRequest(username=username, password="Pas!sw0rd", role=UserRole.USER)

        api_manager.admin_steps.create_invalid_user(create_user_request)

    @pytest.mark.parametrize(
        "password",
        ["Пас!св0рд", "Pas!sw0", "pas!sw0rd", "PAS!SW0RD", "Passw0rd", "Pas!sword"]
    )
    def test_create_user_invalid_password(self, password, api_manager):
        create_user_request = CreateUserRequest(username="Max2141", password=password, role=UserRole.USER)

        api_manager.admin_steps.create_invalid_user(create_user_request)
import allure
import pytest

from src.main.api.foundation.asserts import Asserts
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.request_dto.create_user_request import CreateUserRequest
from src.main.api.models.user_role import UserRole

@pytest.mark.api
class TestCreateUser:
    @pytest.mark.parametrize(
        "user_request",
        [RandomModelGenerator.generate(CreateUserRequest)]
    )
    @allure.title("Успешное создание пользователя")
    def test_create_user_valid(self, api_manager, user_request):
        user = api_manager.admin_steps.create_user(user_request)

        Asserts.user(user).username_is(user_request.username).role_is(user_request.role)

    @pytest.mark.parametrize(
        "username",
        ["абв", "Ab", "Alnfkjdasaytrbfh", "Abv!"]
    )
    @allure.title("Ошибка создания пользователя: неверное имя")
    def test_create_user_invalid_username(self, username, api_manager):
        create_user_request = CreateUserRequest(username=username, password="Pas!sw0rd", role=UserRole.USER)

        api_manager.admin_steps.create_invalid_user(create_user_request)

    @pytest.mark.parametrize(
        "password",
        ["Пас!св0рд", "Pas!sw0", "pas!sw0rd", "PAS!SW0RD", "Passw0rd", "Pas!sword"]
    )
    @allure.title("Ошибка создания пользователя: неверный пароль")
    def test_create_user_invalid_password(self, password, api_manager):
        create_user_request = CreateUserRequest(username="Max2141", password=password, role=UserRole.USER)

        api_manager.admin_steps.create_invalid_user(create_user_request)
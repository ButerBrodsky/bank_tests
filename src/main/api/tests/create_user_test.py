import allure
import pytest

from src.main.api.foundation.asserts.proxy import asserts
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.request_dto.create_user_request import CreateUserRequest
from src.main.api.models.user_role import UserRole

@pytest.mark.api
class TestCreateUser:
    wrong_usernames = ["кириллица_имя", "no", "login_more_then_fifteen_characters", "login_with_special_characters!:)"]
    wrong_passwords = ["Кириллица_пар0ль!", "N0e!ght", "n0tcapitalized!", "N0T!LOWER", "With0utSpecChar", "NoDigits!"]
    

    @pytest.mark.parametrize(
        "user_request",
        [RandomModelGenerator.generate(CreateUserRequest)]
    )
    @allure.title("Успешное создание пользователя")
    def test_create_user_valid(self, api_manager, user_request):
        user = api_manager.admin_steps.create_user(user_request)

        asserts.username_is(user, user_request.username)
        asserts.role_is(user, user_request.role)

    @pytest.mark.parametrize("username", wrong_usernames)
    @allure.title("Ошибка создания пользователя: неверное имя")
    def test_create_user_invalid_username(self, username, api_manager):
        create_user_request = CreateUserRequest(username=username, password="Pas!sw0rd", role=UserRole.USER)

        api_manager.admin_steps.create_invalid_user(create_user_request)

    @pytest.mark.parametrize("password",wrong_passwords)
    @allure.title("Ошибка создания пользователя: неверный пароль")
    def test_create_user_invalid_password(self, password, api_manager):
        create_user_request = CreateUserRequest(username="ButerBrodsky0", password=password, role=UserRole.USER)

        api_manager.admin_steps.create_invalid_user(create_user_request)
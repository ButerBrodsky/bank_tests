import allure
import pytest
from src.main.api.models.request_dto.login_user_request import LoginUserRequest
from src.main.api.models.user_role import UserRole

@pytest.mark.api
class TestUserLogin:
    @allure.title("Успешная авторизация за админа")
    def test_login_admin(self, api_manager):
        request = LoginUserRequest(username="admin", password="123456")
        response = api_manager.admin_steps.login_user(request)

        assert request.username == response.user.username
        assert response.user.role == UserRole.ADMIN

    @allure.title("Успешная авторизация за пользователя")
    def test_login_user(self, api_manager, user_request):
        response = api_manager.admin_steps.login_user(user_request)

        assert user_request.username == response.user.username
        assert response.user.role == UserRole.USER
import pytest
from playwright.sync_api import sync_playwright

from src.main.ui.utils.constants import Urls


@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as p:
        yield p


@pytest.fixture(scope="session")
def browser(playwright_instance):
    browser_instance = playwright_instance.chromium.launch(headless=True)
    yield browser_instance
    browser_instance.close()


@pytest.fixture
def page(browser):
    context = browser.new_context()
    page_instance = context.new_page()
    yield page_instance
    context.close()


@pytest.fixture
def auth_page(page):
    # Авторизация
    page.goto(Urls.MAIN)
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.locator("#login-button").click()
    return page  # Возвращаем авторизованную страницу

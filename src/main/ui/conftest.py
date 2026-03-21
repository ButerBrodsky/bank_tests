import os

import pytest
from playwright.sync_api import sync_playwright

from src.main.ui.utils.allure_attach import attach_screenshot, attach_trace, attach_video
from src.main.ui.utils.constants import Urls

def artifacts_dir() -> str:
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    return os.path.join(root, "test-results", "ui")


def artifact_paths(test_name: str) -> tuple[str, str]:
    safe_name = test_name.replace("/", "_").replace("::", "_")
    base = artifacts_dir()
    video_dir = os.path.join(base, "videos", safe_name)
    trace_path = os.path.join(base, "traces", f"{safe_name}.zip")
    return video_dir, trace_path


def create_recorded_context(browser, video_dir: str):
    context = browser.new_context(
        record_video_dir=video_dir,
        record_video_size={"width": 1280, "height": 720},
    )
    context.tracing.start(screenshots=True, snapshots=True, sources=True)
    return context


def attach_failure_artifacts(page_instance, context, trace_path: str):
    try:
        attach_screenshot(page_instance, name="Failure screenshot")
    except Exception:
        pass
    try:
        context.tracing.stop(path=trace_path)
        attach_trace(trace_path, name="Trace")
    except Exception:
        pass


def teardown_context(page_instance, context, trace_path: str, failed: bool):
    if failed:
        attach_failure_artifacts(page_instance, context, trace_path)

    video = page_instance.video
    context.close()

    if failed and video:
        try:
            attach_video(video.path(), name="Video")
        except Exception:
            pass


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)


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
def page(browser, request):
    os.makedirs(artifacts_dir(), exist_ok=True)
    video_dir, trace_path = artifact_paths(request.node.name)

    context = create_recorded_context(browser, video_dir)
    page_instance = context.new_page()

    yield page_instance

    failed = getattr(request.node, "rep_call", None) and request.node.rep_call.failed
    teardown_context(page_instance, context, trace_path, failed)


@pytest.fixture
def auth_page(page):
    # Авторизация
    page.goto(Urls.MAIN)
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.locator("#login-button").click()
    return page  # Возвращаем авторизованную страницу

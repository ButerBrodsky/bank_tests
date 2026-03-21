import functools
import allure
from playwright.sync_api import Page


def with_screenshot(func):
    @functools.wraps(func)
    def wrapper(self, *args, **kwargs):
        result = func(self, *args, **kwargs)
        attach_screenshot(self.page)
        return result

    return wrapper


def attach_screenshot(page: Page, name: str = "Screenshot") -> None:
    if page:
        screenshot = page.screenshot()
        allure.attach(screenshot, name, allure.attachment_type.PNG)


def attach_trace(trace_path: str, name: str = "Trace") -> None:
    if trace_path:
        try:
            with open(trace_path, "rb") as f:
                allure.attach(f.read(), name, allure.attachment_type.TEXT, extension="zip")
        except (OSError, FileNotFoundError):
            pass


def attach_video(video_path: str, name: str = "Video") -> None:
    if video_path:
        try:
            with open(video_path, "rb") as f:
                allure.attach(f.read(), name, allure.attachment_type.WEBM, extension="webm")
        except (OSError, FileNotFoundError):
            pass

from playwright.sync_api import Page, expect


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page

    def navigate(self, url: str) -> None:
        self.page.goto(url)

    def get_title(self) -> str:
        return self.page.title()

    def get_current_url(self) -> str:
        return self.page.url

    def wait_for_url(self, url_pattern: str, timeout: int = 10_000) -> None:
        self.page.wait_for_url(url_pattern, timeout=timeout)

    def is_visible(self, locator) -> bool:
        return locator.is_visible()

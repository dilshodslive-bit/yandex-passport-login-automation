import pytest
from playwright.sync_api import Page
from pages.login_page import LoginPage

@pytest.fixture
def login_page(app_page: Page) -> LoginPage:
    """Yandex.Passport kirish sahifasini oching."""
    page = LoginPage(app_page)
    page.open()
    return page

@pytest.fixture
def valid_login() -> str:
    """Parol kiritishga o'tishni tekshirish uchun mavjud login."""
    return "yandex"

@pytest.fixture
def invalid_logins() -> list[str]:
    """Xatolikka olib kelishi kerak bo'lgan loginlar."""
    return [
        "this_login_does_not_exist_xyz_12345",
        "user name",
        "user@",
        "!@#$%",
    ]

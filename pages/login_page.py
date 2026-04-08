import allure
from playwright.sync_api import Page, expect

from pages.base_page import BasePage


class LoginPage(BasePage):
    URL = "https://passport.yandex.ru/auth"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.login_input = page.get_by_test_id("text-field-input")
        self.submit_button = page.get_by_test_id("add-user-next")
        self.password_input = page.get_by_test_id("text-field-input")

        # Yuborgandan so'ng xatolar paydo bo'ladi - data-testid bo'yicha qidiruv
        self.login_error = page.get_by_test_id("field-error")

        # Ссылка на регистрацию
        self.register_link = page.get_by_test_id("add-user-create")

    @allure.step("Kirish sahifasini oching")
    def open(self) -> "LoginPage":
        self.navigate(self.URL)
        self.login_input.wait_for(state="visible", timeout=15_000)
        return self

    @allure.step("Kirish raqamini kiriting: {login}")
    def enter_login(self, login: str) -> "LoginPage":
        self.login_input.fill(login)
        return self

    @allure.step("'Keyingi' tugmasini bosing")
    def click_submit(self) -> "LoginPage":
        self.submit_button.click()
        return self

    @allure.step("Parolni kiriting")
    def enter_password(self, password: str) -> "LoginPage":
        self.password_input.wait_for(state="visible", timeout=10_000)
        self.password_input.fill(password)
        return self

    @allure.step("Kirish: login={login}")
    def login(self, login: str, password: str) -> "LoginPage":
        self.enter_login(login)
        self.click_submit()
        self.enter_password(password)
        self.click_submit()
        return self

    def get_login_error_text(self) -> str:
        self.login_error.wait_for(state="visible", timeout=5_000)
        return self.login_error.inner_text()

    def is_password_step(self) -> bool:
        return self.password_input.is_visible()

    def is_login_error_visible(self) -> bool:
        try:
            self.login_error.wait_for(state="visible", timeout=5_000)
            return True
        except Exception:
            return False

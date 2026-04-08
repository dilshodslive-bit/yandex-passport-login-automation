import allure
import pytest
from playwright.sync_api import expect
from pages.login_page import LoginPage

@allure.feature("Autentifikatsiya")
@allure.story("Kirish sahifasi")
class TestLoginPage:

    @allure.title("Kirish sahifasi to'g'ri ochiladi.")
    @pytest.mark.smoke
    def test_login_page_opens(self, login_page: LoginPage):
        expect(login_page.login_input).to_be_visible()
        expect(login_page.submit_button).to_be_visible()

    @allure.title("Sahifa sarlavhasi - 'Авторизация'")
    @pytest.mark.smoke
    def test_page_title(self, login_page: LoginPage):
        assert "Авторизация" in login_page.get_title()

    @allure.title("Sahifa URL manzili to'g'ri")
    @pytest.mark.smoke
    def test_page_url(self, login_page: LoginPage):
        assert "passport.yandex.ru" in login_page.get_current_url()

    @allure.title("Ro'yxatdan o'tish havolasi ko'rsatiladi")
    @pytest.mark.smoke
    def test_register_link_visible(self, login_page: LoginPage):
        expect(login_page.register_link).to_be_visible()

    @allure.title("Bo'sh kirish - tasdiqlash xatosi ko'rsatiladi")
    @pytest.mark.negative
    def test_empty_login_shows_error(self, login_page: LoginPage):
        login_page.click_submit()
        assert login_page.is_login_error_visible(), "Agar kirish bo'sh bo'lsa, xato ko'rsatilmaydi."

    @allure.title("Noto'g'ri kirish xatolikka olib keladi")
    @pytest.mark.negative
    def test_invalid_login_shows_error(self, login_page: LoginPage, invalid_logins: list[str]):
        for login in invalid_logins:
            login_page.open()
            login_page.enter_login(login)
            login_page.click_submit()
            assert login_page.is_login_error_visible(), (
                f"Xatolik kirish uchun ko'rsatilmaydi: '{login}'"
            )

    @allure.title("To'g'ri loginni kiritgandan so'ng, parolni kiritishga o'ting")
    @pytest.mark.regression
    def test_valid_login_proceeds_to_password(self, login_page: LoginPage, valid_login: str):
        login_page.enter_login(valid_login)
        login_page.click_submit()
        expect(login_page.password_input).to_be_visible(timeout=10_000)
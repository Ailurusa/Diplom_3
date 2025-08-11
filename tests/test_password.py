import allure

from data import TestUser
from locators.password_reset_locators import PasswordResetLocators
from pages.login_page import LoginPage
from pages.main_page import MainPage


class TestPasswordPage:
    @allure.title("Переход на экран «Восстановление пароля»")
    @allure.description("Со страницы логина переходим по ссылке «Восстановить пароль» и проверяем заголовок/URL.")
    def test_open_recovery_page(self, browser_driver):
        login = LoginPage(browser_driver)
        screen = MainPage(browser_driver)
        screen.go_to_login()
        login.goto_forgot_password()
        assert login.is_visible(PasswordResetLocators.PAGE_HEADER)

    @allure.title("Отправка email для восстановления")
    @allure.description("Вводим email на экране «Восстановление пароля», после отправки открывается /reset-password.")
    def test_recovery_email_submit(self, browser_driver):
        login = LoginPage(browser_driver)
        screen = MainPage(browser_driver)
        screen.go_to_login()
        login.goto_forgot_password()
        login.fill_field(PasswordResetLocators.EMAIL_INPUT, TestUser.email)
        login.tap(PasswordResetLocators.SUBMIT_BTN)
        assert login.wait_url_contains("reset-password")

    @allure.title("Показать/скрыть пароль, поле активно")
    @allure.title("Проверка, что переключатель делает пароль видимым и поле активным")
    def test_password_is_visible(self, browser_driver):
        login = LoginPage(browser_driver)
        screen = MainPage(browser_driver)
        screen.go_to_login()
        login.goto_forgot_password()
        login.fill_field(PasswordResetLocators.EMAIL_INPUT, TestUser.email)
        login.tap(PasswordResetLocators.SUBMIT_BTN)
        login.set_password_reset(TestUser.password)
        assert not login.is_password_visible(), "Пароль не должен быть видимым"
        login.toggle_password_visibility()
        assert login.is_password_visible(), "Пароль не стал видимым"

    @allure.title("Показать/скрыть пароль делает поле активным и меняет тип ввода")
    @allure.description("По умолчанию пароль скрыт; после клика по «глазу» становится видимым")
    def test_password_is_hidden(self, browser_driver):
        login = LoginPage(browser_driver)
        screen = MainPage(browser_driver)
        screen.go_to_login()
        login.goto_forgot_password()
        login.fill_field(PasswordResetLocators.EMAIL_INPUT, TestUser.email)
        login.tap(PasswordResetLocators.SUBMIT_BTN)
        login.set_password_reset(TestUser.password)
        login.toggle_password_visibility()
        assert login.is_password_visible()
        login.toggle_password_visibility()
        assert not login.is_password_visible()

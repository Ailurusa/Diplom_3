import allure
from selenium.common import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from locators.home_page_locators import HomePageLocators
from locators.login_locators import LoginLocators
from locators.password_reset_locators import PasswordResetLocators
from pages.base_page import BasePage


class LoginPage(BasePage):
    @allure.step('Ожидание загрузки формы входа')
    def wait_login_form(self):
        self.wait_for_visibility(LoginLocators.LOGIN_SUBMIT_BTN)

    @allure.step('Ввод email пользователя')
    def set_email(self, email):
        self.fill_field(LoginLocators.EMAIL_INPUT_FIELD, email)

    @allure.step('Ввод пароля пользователя')
    def set_password(self, password):
        self.fill_field(LoginLocators.PASSWORD_INPUT_FIELD, password)

    @allure.step('Отправка формы входа')
    def submit_login(self):
        self.tap(LoginLocators.LOGIN_SUBMIT_BTN)

    @allure.step('Авторизация пользователя')
    def sign_in(self, email, password):
        self.wait_login_form()
        self.set_email(email)
        self.set_password(password)
        for _ in range(2):  # максимум две попытки
            self.submit_login()
            try:
                WebDriverWait(self.browser, 15).until(
                    EC.visibility_of_element_located(HomePageLocators.HERO_TITLE)
                )
                return
            except TimeoutException:
                pass
        raise AssertionError('Не удалось войти')

    @allure.step('Переход на страницу восстановления пароля')
    def goto_forgot_password(self):
        self.tap(LoginLocators.PASSWORD_RESET_LINK)

    @allure.step("Проверка, видим ли пароль")
    def is_password_visible(self):
        input_type = self.get_element_attribute(PasswordResetLocators.NEW_PASSWORD_INPUT, "type")
        is_visible = input_type == "text"
        return is_visible

    @allure.step("Показать или скрыть пароль через иконку")
    def toggle_password_visibility(self):
        self.wait_for_visibility(PasswordResetLocators.TOGGLE_PWD_ICON)
        self.tap(PasswordResetLocators.TOGGLE_PWD_ICON)

    @allure.step('Ввод пароля пользователя для восстановления')
    def set_password_reset(self, password):
        self.fill_field(PasswordResetLocators.NEW_PASSWORD_INPUT, password)

    @allure.step("Получение текущего адреса страницы")
    def get_current_page_url(self):
        return self.get_current_url()

    @allure.step("Переход в историю заказов через профиль")
    def open_order_history_from_profile(self):
        self.is_visible(HomePageLocators.NAVBAR_PROFILE_LINK)
        self.tap(LoginLocators.HISTORY_ORDERS_BUTTON)
        self.wait_url_contains("order-history")

    @allure.step("Выход из профиля пользователя")
    def perform_logout(self):
        self.is_visible(LoginLocators.LOGOUT_BUTTON)
        self.tap(LoginLocators.LOGOUT_BUTTON)

    @allure.step("Проверка видимости кнопки входа в аккаунт")
    def is_login_button_visible(self):
        return self.is_visible(LoginLocators.LOGIN_SUBMIT_BTN)

    @allure.step('Перейти в ЛК')
    def go_to_pa(self):
        self.wait_clickable(LoginLocators.NAVBAR_PROFILE_LINK)
        self.click_element_with_retry(LoginLocators.NAVBAR_PROFILE_LINK)

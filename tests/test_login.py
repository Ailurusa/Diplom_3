import allure

from data import TestUser
from pages.login_page import LoginPage
from pages.main_page import MainPage
from urls import PROFILE_URL, ORDERS_HISTORY_URL


class TestLogin:
    @allure.title("Переход в ЛК из хедера после авторизации")
    @allure.description("Авторизуемся, кликаем «Личный Кабинет», дожидаемся /account/profile и проверяем URL/элементы.")
    def test_open_personal_account_page(self, browser_driver):
        login = LoginPage(browser_driver)
        screen = MainPage(browser_driver)
        screen.go_to_login()
        login.sign_in(TestUser.email, TestUser.password)
        login.go_to_pa()
        current_url = login.get_current_page_url()
        assert current_url == PROFILE_URL

    @allure.title("Переход в историю заказов через ЛК")
    @allure.description("Из профиля открываем «История заказов», ждём /account/order-history и сверяем URL.")
    def test_open_order_history_from_profile(self, browser_driver):
        login = LoginPage(browser_driver)
        screen = MainPage(browser_driver)
        screen.go_to_login()
        login.sign_in(TestUser.email, TestUser.password)
        login.go_to_pa()
        login.open_order_history_from_profile()
        current_url = login.get_current_page_url()
        assert current_url == ORDERS_HISTORY_URL

    @allure.title("Выход из ЛК")
    @allure.description("Открываем профиль, нажимаем «Выход», проверяем, что появилась кнопка «Войти».")
    def test_logout(self, browser_driver):
        login = LoginPage(browser_driver)
        screen = MainPage(browser_driver)
        screen.go_to_login()
        login.sign_in(TestUser.email, TestUser.password)
        login.go_to_pa()
        login.perform_logout()
        assert login.is_login_button_visible()

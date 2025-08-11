import allure

from locators.burger_builde_locators import BurgerBuilderLocators
from locators.feed_orders_locators import FeedOrdersLocators
from locators.home_page_locators import HomePageLocators
from pages.base_page import BasePage
from seletools.actions import drag_and_drop


class MainPage(BasePage):

    @allure.step('Открыть раздел ленты заказов')
    def open_feed_section(self):
        self.tap(HomePageLocators.NAVBAR_FEED_TAB)
        self.wait_for_visibility(FeedOrdersLocators.TOTAL_DONE_COUNTER)

    @allure.step('Открыть раздел конструктора')
    def open_builder_section(self):
        self.tap(HomePageLocators.NAVBAR_CONSTRUCTOR_TAB)

    @allure.step('Войти в аккаунт через главную')
    def go_to_login(self):
        self.tap(HomePageLocators.LOGIN_MAIN_BTN)

    @allure.step('Закрыть модальное окно ингредиента')
    def close_ingredient_details(self):
        self.tap(BurgerBuilderLocators.MODAL_DETAILS_CLOSE_BTN)

    @allure.step('Дождаться появления окна деталей')
    def wait_for_ingredient_details(self):
        self.wait_for_visibility(BurgerBuilderLocators.MODAL_INGREDIENT_DETAILS)

    @allure.step('Дождаться появления конструктора')
    def wait_for_builder_screen(self):
        self.wait_for_visibility(BurgerBuilderLocators.HEADER_BURGER_BUILDER)

    @allure.step('Проверить видимость конструктора')
    def is_builder_visible(self):
        return self.is_visible(BurgerBuilderLocators.HEADER_BURGER_BUILDER)

    @allure.step('Проверить видимость ленты заказов')
    def is_feed_visible(self):
        return self.is_visible(FeedOrdersLocators.IN_PROGRESS_SECTION)

    @allure.step('Проверить видимость окна ингредиента')
    def is_details_visible(self):
        return self.is_visible(BurgerBuilderLocators.MODAL_INGREDIENT_DETAILS)

    @allure.step('Ждать скрытия окна ингредиента')
    def wait_details_gone(self):
        self.wait_for_invisibility(BurgerBuilderLocators.MODAL_INGREDIENT_DETAILS)

    @allure.step('Перетащить элемент мышкой')
    def drag_and_drop_native(self, source_elem, target_elem):
        drag_and_drop(self.browser, source_elem, target_elem)

    @allure.step('Поместить ингредиент в бургер')
    def add_ingredient_to_burger(self, ingredient_locator):
        ingredient = self.get_element(ingredient_locator)
        target = self.get_element(BurgerBuilderLocators.DROPZONE_TOP_BUN)
        self.drag_and_drop_native(source_elem=ingredient, target_elem=target)

    @allure.step('Кликнуть на заказ для открытия модального окна с деталями заказа')
    def click_to_order(self):
        self.is_visible(FeedOrdersLocators.ORDER_MODAL)
        self.tap(FeedOrdersLocators.ORDER_MODAL)
        data = self.get_elements(FeedOrdersLocators.ORDER_MODAL_OPENED)
        if data.is_displayed():
            return "Element found"
        else:
            return "Element not found"

    @allure.step("Проверяет отображение модального окна с деталями заказа")
    def verify_order_details(self):
        return self.is_visible(FeedOrdersLocators.ORDER_MODAL_OPENED)

    @allure.step('Получить количество заказов за все время')
    def get_orders_count_all_time(self):
        self.is_visible(FeedOrdersLocators.ALL_ORDER_NUMBERS)
        return self.get_text_from_element(FeedOrdersLocators.ALL_ORDER_NUMBERS)

    @allure.step('Получить количество заказов за сегодня')
    def get_orders_count_today(self):
        self.is_visible(FeedOrdersLocators.NUMBER_ORDER_TODAY)
        return self.get_text_from_element(FeedOrdersLocators.NUMBER_ORDER_TODAY)

    @allure.step('Быстро получить данные о заказах в работе без длительного ожидания')
    def get_orders_in_progress_fast(self):
        work_elements = self.get_elements(FeedOrdersLocators.ORDERS_IN_WORK_LIST)
        for element in work_elements:
            order_id = element.text.strip()
            if order_id.isdigit():
                return order_id

        all_numbers = self.get_elements(FeedOrdersLocators.ALL_ORDER)
        for element in all_numbers:
            order_id = element.text.strip().lstrip('#')
            if order_id.isdigit():
                return order_id

        return "0"

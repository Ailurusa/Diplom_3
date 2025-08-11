import allure
import pytest

from locators.burger_builde_locators import BurgerBuilderLocators
from pages.main_page import MainPage


class TestCoreFunctionality:

    @allure.title("Переход между разделами: Конструктор")
    @allure.description("Переходим в «Лента заказов» и возвращаемся в «Конструктор»")
    def test_navigate_to_constructor(self, browser_driver):
        screen = MainPage(browser_driver)
        screen.wait_for_home_screen(BurgerBuilderLocators.HEADER_BURGER_BUILDER)
        screen.open_feed_section()
        screen.open_builder_section()
        screen.wait_for_builder_screen()
        assert screen.is_builder_visible()

    @allure.title("Переход между разделами: Лента заказов")
    @allure.description("Клик по «Лента заказов» открывает нужный раздел")
    def test_navigate_to_feed(self, browser_driver):
        screen = MainPage(browser_driver)
        screen.wait_for_home_screen(BurgerBuilderLocators.HEADER_BURGER_BUILDER)
        screen.open_feed_section()
        assert screen.is_feed_visible()

    @pytest.mark.parametrize("ingredient", [
        BurgerBuilderLocators.CARD_BUN_R2D3,
        BurgerBuilderLocators.CARD_SAUCE_SPICY_X,
        BurgerBuilderLocators.CARD_FILLING_PROTOSTOMIA
    ])
    @allure.title("Детали ингредиента — модальное окно")
    @allure.description("Клик по карточке ингредиента открывает модальное окно «Детали ингредиента».")
    def test_ingredient_details_modal(self, browser_driver, ingredient):
        allure.dynamic.description(f"Клик по ингредиенту {ingredient[1]}, появление модального окна с деталями")
        screen = MainPage(browser_driver)
        screen.wait_for_home_screen(BurgerBuilderLocators.HEADER_BURGER_BUILDER)
        screen.tap(ingredient)
        screen.wait_for_ingredient_details()
        assert screen.is_details_visible()

    @pytest.mark.parametrize("ingredient", [
        BurgerBuilderLocators.CARD_BUN_R2D3,
        BurgerBuilderLocators.CARD_SAUCE_SPICY_X,
        BurgerBuilderLocators.CARD_FILLING_PROTOSTOMIA
    ])
    @allure.title("Закрытие модального окна деталей")
    @allure.description("Модалка с деталями ингредиента закрывается по клику на крестик и исчезает со страницы.")
    def test_close_ingredient_details_modal(self, browser_driver, ingredient):
        allure.dynamic.description(f"Модалка с деталями {ingredient[1]} закрывается кликом по крестику")
        screen = MainPage(browser_driver)
        screen.wait_for_home_screen(BurgerBuilderLocators.HEADER_BURGER_BUILDER)
        screen.tap(ingredient)
        screen.wait_for_ingredient_details()
        screen.close_ingredient_details()
        screen.wait_details_gone()
        assert not screen.is_details_visible()

    @pytest.mark.parametrize(
        "counter_locator, ingredient_locator",
        [
            (BurgerBuilderLocators.COUNTER_R2D3, BurgerBuilderLocators.CARD_BUN_R2D3),
            (BurgerBuilderLocators.COUNTER_SPICY_X, BurgerBuilderLocators.CARD_SAUCE_SPICY_X),
            (BurgerBuilderLocators.COUNTER_PROTOSTOMIA, BurgerBuilderLocators.CARD_FILLING_PROTOSTOMIA)
        ]
    )
    @allure.title("Проверка увеличения счётчика ингредиента")
    @allure.description("После перетаскивания ингредиента в конструктор счётчик на карточке должен увеличиться.")
    def test_counter_increment_on_drag(self, browser_driver, counter_locator, ingredient_locator):
        allure.dynamic.description(f"Добавляем ингредиент {ingredient_locator[1]}, проверяем рост счётчика")
        screen = MainPage(browser_driver)
        screen.wait_for_home_screen(BurgerBuilderLocators.HEADER_BURGER_BUILDER)
        before = screen.extract_int(counter_locator)
        screen.wait_for_visibility(ingredient_locator)
        screen.add_ingredient_to_burger(ingredient_locator)
        after = screen.extract_int(counter_locator)
        with allure.step("Счётчик ингредиента должен увеличиться"):
            assert before < after

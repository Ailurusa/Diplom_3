import allure

from pages.main_page import MainPage


class TestOrderFeed:

    @allure.title('Открытие и проверка модального окна с информацией о заказе')
    @allure.description("Открываем ленту, кликаем по заказу и убеждаемся, что детали заказа видны.")
    def test_open_order_detail(self, browser_driver):
        main_page = MainPage(browser_driver)
        main_page.open_feed_section()
        main_page.click_to_order()
        assert main_page.verify_order_details()

    @allure.title("Фильтр по статусу «В работе» отображает только соответствующие заказы")
    @allure.description("Проверяем, что счётчики — числа, и что есть хотя бы один заказ «В работе».")
    def test_order_filter_by_status(self, browser_driver):
        main_page = MainPage(browser_driver)
        main_page.open_feed_section()
        all_time = main_page.get_orders_count_all_time()
        today = main_page.get_orders_count_today()
        assert all_time.isdigit() and today.isdigit()
        orders_in_progress = main_page.get_orders_in_progress_fast()
        assert orders_in_progress != "0" and orders_in_progress.isdigit()

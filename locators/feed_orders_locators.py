from selenium.webdriver.common.by import By


class FeedOrdersLocators:
    IN_PROGRESS_SECTION = (By.XPATH, "//ul[contains(@class, 'orderListReady__1YFem')]")
    TOTAL_DONE_COUNTER = (
        By.XPATH,
        "//div[@class='undefined mb-15']//p[contains(@class, 'OrderFeed_number__2MbrQ') and normalize-space(text())]"
    )
    ORDER_MODAL = (By.XPATH, './/a[@class="OrderHistory_link__1iNby"]')
    ORDER_MODAL_OPENED = (By.XPATH, './/h2[@class="text text_type_main-medium mb-2"]')
    ALL_ORDER_NUMBERS = (By.XPATH, "(.//p[@class= 'OrderFeed_number__2MbrQ text text_type_digits-large'])[1]")
    NUMBER_ORDER_TODAY = (By.XPATH, "(.//p[@class= 'OrderFeed_number__2MbrQ text text_type_digits-large'])[2]")
    ORDERS_IN_WORK_LIST = (By.XPATH, '//p[text()="В работе"]/following-sibling::ul/li')
    ALL_ORDER = (By.XPATH, '//p[contains(@class, "text_type_digits-default")]')

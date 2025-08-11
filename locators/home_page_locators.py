from selenium.webdriver.common.by import By


class HomePageLocators:
    LOGIN_MAIN_BTN = (By.CSS_SELECTOR, ".button_button__33qZ0")
    NAVBAR_PROFILE_LINK = (By.XPATH, '//p[text()="Личный Кабинет"]')
    NAVBAR_CONSTRUCTOR_TAB = (By.XPATH, "//p[text()='Конструктор']")
    NAVBAR_FEED_TAB = (By.XPATH, "//p[contains(text(),'Лента Заказов')]")
    HERO_TITLE = (By.XPATH, "//h1[text()='Соберите бургер']")

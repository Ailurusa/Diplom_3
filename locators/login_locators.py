from selenium.webdriver.common.by import By


class LoginLocators:
    PASSWORD_RESET_LINK = (By.XPATH, './/a[@href="/forgot-password"]')
    LOGIN_SUBMIT_BTN = (By.XPATH, '//button[text()="Войти"]')
    EMAIL_INPUT_FIELD = (By.XPATH, './/input[@name="name"]')
    PASSWORD_INPUT_FIELD = (
    By.XPATH, "//div[contains(@class, 'input__container')]//input[@type='password' and @name='Пароль']")
    HISTORY_ORDERS_BUTTON = (By.XPATH, '//a[text()="История заказов"]')
    LOGOUT_BUTTON = (By.XPATH, '//button[text()="Выход"]')
    NAVBAR_PROFILE_LINK = (By.XPATH, ".//p[text()='Личный Кабинет']")

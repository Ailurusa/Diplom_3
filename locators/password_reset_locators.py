from selenium.webdriver.common.by import By


class PasswordResetLocators:
    EMAIL_INPUT = (By.XPATH, "//input[@type='text' and @name='name']")
    NEW_PASSWORD_INPUT = (By.XPATH, "//input[@name='Введите новый пароль']")
    SUBMIT_BTN = (By.XPATH, "//button[text()='Восстановить']")
    TOGGLE_PWD_ICON = (By.XPATH, "//div[contains(@class,'input__icon-action')]/*[local-name() = 'svg']")
    PAGE_HEADER = (By.XPATH, "//h2[text()='Восстановление пароля']")
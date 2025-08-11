import allure
from selenium.common import ElementClickInterceptedException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, browser):
        self.browser = browser

    @allure.step('Ждем появления основного элемента страницы')
    def wait_for_home_screen(self, locator, timeout=10):
        WebDriverWait(self.browser, timeout).until(
            EC.visibility_of_element_located(locator)
        )
        return self.browser.find_element(*locator)

    @allure.step('Ждем, пока элемент станет видимым')
    def wait_for_visibility(self, locator, timeout=20):
        return WebDriverWait(self.browser, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step('Ждем, пока элемент исчезнет')
    def wait_for_invisibility(self, locator):
        WebDriverWait(self.browser, 10).until_not(
            EC.visibility_of_element_located(locator)
        )

    @allure.step('Клик по элементу')
    def tap(self, locator, timeout=10):
        element = WebDriverWait(self.browser, timeout).until(
            EC.element_to_be_clickable(locator)
        )
        element.click()

    @allure.step('Ввод текста в поле')
    def fill_field(self, locator, text, timeout: int = 10):
        field = WebDriverWait(self.browser, timeout).until(
            EC.visibility_of_element_located(locator)
        )
        field.clear()
        field.send_keys(text)

    @allure.step('Получение числа из текста элемента')
    def extract_int(self, locator, timeout=10):
        # дождались, что элемент видим
        elem = WebDriverWait(self.browser, timeout).until(
            EC.visibility_of_element_located(locator))
        try:
            self.browser.execute_script("arguments[0].scrollIntoView({block:'center'});", elem)
        except Exception:
            pass
        text = (elem.text or elem.get_attribute("textContent") or "").strip()
        text = text.replace("\u00A0", "").replace("\u202F", "")
        digits = ''.join(ch for ch in text if ch.isdigit())
        return int(digits) if digits else 0

    @allure.step('Проверка, что элемент отображается')
    def is_visible(self, locator):
        try:
            return self.browser.find_element(*locator).is_displayed()
        except Exception:
            return False

    @allure.step('Поиск одного элемента')
    def get_element(self, locator):
        method, value = locator
        return self.browser.find_element(method, value)

    @allure.step('Поиск нескольких элементов')
    def get_elements(self, locator):
        method, value = locator
        return self.browser.find_elements(method, value)

    def get_text_from_element(self, locator):
        return self.wait_for_home_screen(locator).text

    @allure.step("Ожидание, что URL содержит: {substring}")
    def wait_url_contains(self, substring, timeout=10):
        try:
            WebDriverWait(self.browser, timeout).until(
                EC.url_contains(substring))
            return True
        except:
            return False

    @allure.step("Получение атрибута элемента")
    def get_element_attribute(self, locator, attribute, timeout: int = 10):
        return self.wait_for_visibility(locator, timeout).get_attribute(attribute)

    @allure.step("Получение текущего URL")
    def get_current_url(self):
        return self.browser.current_url

    @allure.step("Найти элемент: {locator}")
    def find_element(self, locator, timeout=20):
        return WebDriverWait(self.browser, timeout).until(
            EC.presence_of_element_located(locator))

    @allure.step("Ожидание кликабельности элемента: {locator}")
    def wait_clickable(self, locator, timeout=15):
        return WebDriverWait(self.browser, timeout).until(
            EC.element_to_be_clickable(locator))

    @allure.step('Клик с обработкой перехваченного клика')
    def click_element_with_retry(self, locator, timeout=20):
        element = None  # Инициализация переменной заранее
        try:
            element = self.wait_clickable(locator, timeout)
            element.click()
        except ElementClickInterceptedException:
            try:
                self.wait_for_invisibility(
                    (By.CSS_SELECTOR, "div.Modal_modal_overlay__x2ZCr"),
                    timeout
                )
                if element:  # Проверяем, что element был найден ранее
                    element.click()
            except Exception:
                if element:  # Проверяем, что element существует
                    self.browser.execute_script("arguments[0].click();", element)
                else:
                    raise
        except Exception as e:
            raise Exception(f"Не удалось кликнуть на элемент: {e}")
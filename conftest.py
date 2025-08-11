import allure
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager

from urls import BASE_URL


@pytest.fixture(params=["chrome", "firefox"], scope="function")
def browser_driver(request):
    current = request.param
    with allure.step(f"Открытие браузера: {current}"):
        if current == "chrome":
            options = webdriver.ChromeOptions()
            driver = webdriver.Chrome(
                service=ChromeService(ChromeDriverManager().install()),
                options=options
            )
        elif current == "firefox":
            options = webdriver.FirefoxOptions()
            driver = webdriver.Firefox(
                service=FirefoxService(GeckoDriverManager().install()),
                options=options
            )
        else:
            raise RuntimeError(f"Неизвестный браузер: {current}")

        driver.maximize_window()
        driver.get(BASE_URL)
        yield driver
        driver.quit()

from selenium.webdriver.common.by import By


class BurgerBuilderLocators:
    HEADER_BURGER_BUILDER = (By.XPATH, "//h1[text()='Соберите бургер']")
    DROPZONE_TOP_BUN = (By.XPATH, "//div[contains(@class,'constructor-element_pos_top')]")
    CARD_BUN_R2D3 = (By.XPATH, "//p[text()='Флюоресцентная булка R2-D3']")
    CARD_SAUCE_SPICY_X = (By.XPATH, "//p[text()='Соус Spicy-X']")
    CARD_FILLING_PROTOSTOMIA = (By.XPATH, "//p[text()='Мясо бессмертных моллюсков Protostomia']")
    MODAL_INGREDIENT_DETAILS = (By.XPATH, "//h2[text()='Детали ингредиента']")
    MODAL_DETAILS_CLOSE_BTN = (By.XPATH, "//section[contains(@class,'Modal_modal_opened')]//button")
    COUNTER_SPICY_X = (
    By.XPATH, "//a[@href='/ingredient/61c0c5a71d1f82001bdaaa72']//p[contains(@class,'counter__num')]")
    COUNTER_R2D3 = (By.XPATH, "//a[@href='/ingredient/61c0c5a71d1f82001bdaaa6d']//p[contains(@class,'counter__num')]")
    COUNTER_PROTOSTOMIA = (
    By.XPATH, "//a[@href='/ingredient/61c0c5a71d1f82001bdaaa6f']//p[contains(@class,'counter__num')]")
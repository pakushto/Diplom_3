from selenium.webdriver.common.by import By


class ConstructorPageLocators:
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(),'Войти в аккаунт')]")
    PROFILE_BUTTON = (By.XPATH, "//p[contains(text(),'Личный Кабинет')]/parent::a")
    BUN = (By.XPATH, "//a[contains(., 'Флюоресцентная булка')]")
    BUN_COUNTER = (By.XPATH, "//a[contains(., 'Флюоресцентная булка')]//p[contains(@class, 'counter_counter__num')]")
    SAUCE = (By.XPATH, "//a[contains(., 'Соус Spicy-X')]")
    SAUCE_COUNTER = (By.XPATH, "//a[contains(., 'Соус Spicy-X')]//p[contains(@class, 'counter_counter__num')]")
    INGREDIENT_MODAL_TITLE = (By.XPATH, "//section[contains(@class, 'opened')]//h2[contains(text(), 'Детали ингредиента')]")
    MODAL_CROSS_BUTTON = (By.XPATH, "//section[contains(@class, 'opened')]//button[@type='button']")
    CONSTRUCTOR_BASKET = (By.XPATH, "//section[contains(@class, 'basket')]")
    CREATE_ORDER_BUTTON = (By.XPATH, "//button[contains(.,'Оформить заказ')]")
    CREATED_ORDER_ID = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title__')]")
    CREATED_ORDER_INFORMATION = (By.XPATH, "//p[contains(.,'Ваш заказ начали готовить')]")

from selenium.webdriver.common.by import By

class ProfilePageLocators:
    ORDER_HISTORY_BUTTON = (By.XPATH, "//a[contains(text(), 'История заказов')]")
    ORDER_HISTORY_ITEMS = (By.XPATH, "//ul[contains(@class, 'OrderHistory_profileList')]/*")
    FIRST_ORDER_ID = (By.XPATH, "(//p[contains(@class, 'text_type_digits-default')])[1]")
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(text(), 'Выход')]")    
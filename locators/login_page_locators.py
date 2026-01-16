from selenium.webdriver.common.by import By


class LoginPageLocators:
    PASSWORD_RESET_BUTTON = (By.XPATH, "//a[contains(text(),'Восстановить пароль')]")
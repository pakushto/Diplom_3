from selenium.webdriver.common.by import By


class PasswordResetLocators:
    EMAIL_INPUT = (By.XPATH, "//input[@name='name']")
    RESET_BUTTON = (By.XPATH, "//button[contains(text(), 'Восстановить')]")
    PASSWORD_INPUT_LABEL = (By.XPATH, "//input[@name = 'Введите новый пароль']/preceding-sibling::label")
    CODE_INPUT_LABEL = (By.XPATH, "//input[@name = 'name']/preceding-sibling::label")
    PASSWORD_VISIBILITY_BUTTON = (By.XPATH, "//input[@name='Введите новый пароль']/following-sibling::div")
    PASSWORD_INPUT_ELEMENT = ((By.XPATH, "//input[@name='Введите новый пароль']/parent::div"))


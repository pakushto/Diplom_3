from selenium.webdriver.common.by import By


class LoaderLocators:
    LOADER = (By.XPATH, "//img[@alt='loading animation']/parent::div")
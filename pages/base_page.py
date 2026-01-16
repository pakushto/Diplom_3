from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from data import Config

from seletools.actions import drag_and_drop


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def wait_and_find_elements(self, locator):
        return WebDriverWait(self.driver, Config.DEFAULT_TIMEOUT).until(EC.visibility_of_all_elements_located(locator))

    def wait_and_find_element(self, locator):
        return WebDriverWait(self.driver, Config.DEFAULT_TIMEOUT).until(EC.visibility_of_element_located(locator))
    
    def wait_and_click_on_element(self, locator):
        element = self.wait_and_find_element(locator)
        element.click()

    def wait_and_js_click_on_element(self, locator):
        element = self.wait_and_find_element(locator)
        self.driver.execute_script("arguments[0].click();", element)

    def wait_loader(self, locator):
        return WebDriverWait(self.driver, Config.DEFAULT_TIMEOUT).until(EC.invisibility_of_element(locator))
    
    def get_current_url(self, url):
        WebDriverWait(self.driver, Config.DEFAULT_TIMEOUT).until(EC.url_contains(url))
        return self.driver.current_url
    
    def send_keys_to_element(self, locator, text):
        element = self.wait_and_find_element(locator)
        element.send_keys(text)

    def get_element_attribute(self, locator, attribute):
        return self.wait_and_find_element(locator).get_attribute(attribute)
    
    def wait_for_local_storage_key_deleted(self, key):
        WebDriverWait(self.driver, Config.DEFAULT_TIMEOUT).until(
            lambda d: d.execute_script("return localStorage.getItem(arguments[0]) === null;", key)
        )
        return True
    
    def wait_for_element_not_visible(self, locator):
        return WebDriverWait(self.driver, Config.DEFAULT_TIMEOUT).until_not(EC.visibility_of_element_located(locator))
    
    def drag_and_drop_element(self, drag_me, drag_here):
        drag_and_drop(self.driver, drag_me, drag_here)
        
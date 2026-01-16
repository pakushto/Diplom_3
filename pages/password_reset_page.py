import allure
from pages.base_page import BasePage
from data import Urls, PasswordResetPageData
from locators.password_reset_page_locators import PasswordResetLocators
from locators.loader_locators import LoaderLocators
from locators.header_locators import HeaderLocators

class PasswordResetPage(BasePage):
    @allure.step('Получить URL страницы восстановления пароля')
    def get_password_reset_page_url(self):
        return self.get_current_url(Urls.RESET_PASSWORD_URL)
    
    @allure.step('Ввести email для восстановления пароля')
    def set_email(self, email):
        self.send_keys_to_element(PasswordResetLocators.EMAIL_INPUT, email)

    @allure.step('Клик по кнопке "Восстановить"')
    def click_on_reset_button(self):
        self.wait_loader(LoaderLocators.LOADER)
        self.wait_and_click_on_element(PasswordResetLocators.RESET_BUTTON)

    @allure.step('Получить текст лейбла поля "Пароль"')
    def get_password_input_label(self):
        element = self.wait_and_find_element(PasswordResetLocators.PASSWORD_INPUT_LABEL)
        return element.text
    
    @allure.step('Получить текст лейбла поля "Введите код из письма"')
    def get_code_input_label(self):
        element = self.wait_and_find_element(PasswordResetLocators.CODE_INPUT_LABEL)
        return element.text
    
    @allure.step('Клик по иконке отображения пароля')
    def click_on_visibility_button(self):
        self.wait_loader(LoaderLocators.LOADER)
        self.wait_and_click_on_element(PasswordResetLocators.PASSWORD_VISIBILITY_BUTTON)

    @allure.step('Проверить, что поле пароля активно')
    def is_password_field_active(self):
        attribute = self.get_element_attribute(PasswordResetLocators.PASSWORD_INPUT_ELEMENT, "class")
        return PasswordResetPageData.ACTIVE_INPUT_CLASS in attribute
    
    @allure.step('Клик по кнопке "Конструктор" в шапке')
    def click_on_constructor_button(self):
        self.wait_loader(LoaderLocators.LOADER)
        self.wait_and_click_on_element(HeaderLocators.CONSTRUCTOR_BUTTON)

    @allure.step('Клик по кнопке "Лента заказов" в шапке')
    def click_on_order_feed_button(self):
        self.wait_loader(LoaderLocators.LOADER)
        self.wait_and_click_on_element(HeaderLocators.ORDER_FEED_BUTTON)    

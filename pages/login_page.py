import allure
from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators
from locators.loader_locators import LoaderLocators
from locators.header_locators import HeaderLocators

class LoginPage(BasePage):
    @allure.step('Клик по кнопке "Восстановить пароль"')
    def click_on_password_reset_button(self):
        self.wait_loader(LoaderLocators.LOADER)
        self.wait_and_click_on_element(LoginPageLocators.PASSWORD_RESET_BUTTON)
    
    @allure.step('Клик по кнопке "Конструктор" в шапке')
    def click_on_constructor_button(self):
        self.wait_loader(LoaderLocators.LOADER)
        self.wait_and_click_on_element(HeaderLocators.CONSTRUCTOR_BUTTON)

    @allure.step('Клик по кнопке "Лента заказов" в шапке')
    def click_on_order_feed_button(self):
        self.wait_loader(LoaderLocators.LOADER)
        self.wait_and_click_on_element(HeaderLocators.ORDER_FEED_BUTTON)

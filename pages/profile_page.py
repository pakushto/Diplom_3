import allure
from pages.base_page import BasePage
from data import Urls
from locators.profile_page_locators import ProfilePageLocators
from locators.loader_locators import LoaderLocators
from locators.header_locators import HeaderLocators


class ProfilePage(BasePage):
    @allure.step('Получить URL страницы профиля')
    def get_password_reset_page_url(self):
        return self.get_current_url(Urls.PROFILE_URL)
    
    @allure.step('Клик по кнопке "История заказов"')
    def click_on_order_history_button(self):
        self.wait_loader(LoaderLocators.LOADER)        
        self.wait_and_click_on_element(ProfilePageLocators.ORDER_HISTORY_BUTTON)

    @allure.step('Проверить наличие заказов в истории')
    def has_orders(self):
        children = self.wait_and_find_elements(ProfilePageLocators.ORDER_HISTORY_ITEMS)
        return len(children) > 0
    
    @allure.step('Проверить, что accessToken удален из localStorage')
    def is_local_storage_access_token_deleted(self):
        return self.wait_for_local_storage_key_deleted("accessToken")
    
    @allure.step('Проверить, что refreshToken удален из localStorage')
    def is_local_storage_refresh_token_deleted(self):
        return self.wait_for_local_storage_key_deleted("refreshToken")
        
    @allure.step('Клик по кнопке "Выход"')
    def click_on_logout_button(self):
        self.wait_loader(LoaderLocators.LOADER)        
        self.wait_and_click_on_element(ProfilePageLocators.LOGOUT_BUTTON)

    @allure.step('Клик по кнопке "Конструктор" в шапке')
    def click_on_constructor_button(self):
        self.wait_loader(LoaderLocators.LOADER)
        self.wait_and_click_on_element(HeaderLocators.CONSTRUCTOR_BUTTON)

    @allure.step('Клик по кнопке "Лента заказов" в шапке')
    def click_on_order_feed_button(self):
        self.wait_loader(LoaderLocators.LOADER)
        self.wait_and_click_on_element(HeaderLocators.ORDER_FEED_BUTTON)

    @allure.step('Получить номер первого заказа в истории')
    def get_order_id(self):
        element = self.wait_and_find_element(ProfilePageLocators.FIRST_ORDER_ID)
        order_id = element.text
        return int(order_id.replace('#', ''))

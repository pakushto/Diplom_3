import allure
from pages.base_page import BasePage
from data import Urls
from locators.header_locators import HeaderLocators
from locators.loader_locators import LoaderLocators
from locators.order_feed_page_locators import OrderFeedPageLocators


class OrderFeedPage(BasePage):
    @allure.step('Получить URL страницы ленты заказов')
    def get_order_feed_page_url(self):
        return self.get_current_url(Urls.ORDER_FEED_URL)      
    
    @allure.step('Клик по кнопке "Конструктор" в шапке')
    def click_on_constructor_button(self):
        self.wait_loader(LoaderLocators.LOADER)        
        self.wait_and_click_on_element(HeaderLocators.CONSTRUCTOR_BUTTON)

    @allure.step('Клик по последнему заказу в ленте')
    def click_on_last_order(self):
        self.wait_loader(LoaderLocators.LOADER)
        self.wait_and_click_on_element(OrderFeedPageLocators.LAST_ORDER)

    @allure.step('Получить заголовок модального окна заказа')
    def get_composition_title(self):
        element = self.wait_and_find_element(OrderFeedPageLocators.COMPOSITION_TITLE)
        return element.text
    
    @allure.step('Проверить, что заказ пользователя отображается в ленте')
    def has_user_order(self, user_order_id):
        by, template = OrderFeedPageLocators.USER_ORDER
        locator = (by, template.format(user_order_id=user_order_id))        
        order = self.wait_and_find_elements(locator)
        return len(order) > 0 

    @allure.step('Проверить, что заказ отображается в колонке "В работе"')
    def is_order_in_work(self, user_order_id):
        by, template = OrderFeedPageLocators.ORDER_IN_WORK
        locator = (by, template.format(user_order_id=user_order_id))
        order = self.wait_and_find_elements(locator)
        return len(order) > 0  
    
    @allure.step('Получить значение счетчика заказов за все время')
    def get_total_orders_all_time(self):
        element = self.wait_and_find_element(OrderFeedPageLocators.TOTAL_ORDERS_ALL_TIME)
        return int(element.text)
    
    @allure.step('Получить значение счетчика заказов за сегодня')
    def get_total_orders_today(self):
        element = self.wait_and_find_element(OrderFeedPageLocators.TOTAL_ORDERS_TODAY)
        return int(element.text)    
    
        

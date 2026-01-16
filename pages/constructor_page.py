import allure
from pages.base_page import BasePage
from locators.constructor_page_locators import ConstructorPageLocators
from locators.loader_locators import LoaderLocators
from locators.header_locators import HeaderLocators
from data import Urls

    

class ConstructorPage(BasePage):
    @allure.step('Клик по кнопке "Личный кабинет"')
    def click_on_profile_button(self):
        self.wait_loader(LoaderLocators.LOADER)
        self.wait_and_click_on_element(ConstructorPageLocators.PROFILE_BUTTON)

    @allure.step('Клик по кнопке "Войти в аккаунт"')
    def click_on_login_button(self):
        self.wait_loader(LoaderLocators.LOADER)
        self.wait_and_click_on_element(ConstructorPageLocators.LOGIN_BUTTON)
    
    @allure.step('Получить URL страницы конструктора бургеров')
    def get_costructor_page_url(self):
        return self.get_current_url(Urls.STELLAR_BURGERS_URL)      

    @allure.step('Клик по кнопке "Лента Заказов"')
    def click_on_order_feed_button(self):
        self.wait_loader(LoaderLocators.LOADER)
        self.wait_and_js_click_on_element(HeaderLocators.ORDER_FEED_BUTTON)

    @allure.step('Клик по ингредиенту')
    def click_on_ingredient(self):
        self.wait_loader(LoaderLocators.LOADER)
        self.wait_and_click_on_element(ConstructorPageLocators.BUN)

    @allure.step('Получить заголовок модального окна ингредиента')
    def get_ingredient_modal_title(self):
        element = self.wait_and_find_element(ConstructorPageLocators.INGREDIENT_MODAL_TITLE)
        return element.text
    
    @allure.step('Закрыть модальное окно ингредиента по крестику')
    def click_on_modal_cross_button(self):
        self.wait_and_js_click_on_element(ConstructorPageLocators.MODAL_CROSS_BUTTON)

    @allure.step('Проверка, что модалка ингредиента закрыта')
    def is_ingredient_modal_not_visible(self):
        return self.wait_for_element_not_visible(ConstructorPageLocators.INGREDIENT_MODAL_TITLE)
    
    @allure.step('Получить текущее значение счетчика булок')
    def get_bun_count(self):
        element = self.wait_and_find_element(ConstructorPageLocators.BUN_COUNTER)
        return int(element.text)
    
    @allure.step('Получить текущее значение счетчика соусов')
    def get_sauce_count(self):
        element = self.wait_and_find_element(ConstructorPageLocators.SAUCE_COUNTER)
        return int(element.text)
    
    @allure.step('Перетащить булку в корзину конструктора')
    def drag_bun_to_basket(self):
        ingredient = self.wait_and_find_element(ConstructorPageLocators.BUN)
        basket = self.wait_and_find_element(ConstructorPageLocators.CONSTRUCTOR_BASKET)
        self.drag_and_drop_element(ingredient, basket)

    @allure.step('Перетащить соус в корзину конструктора')
    def drag_sauce_to_basket(self):
        ingredient = self.wait_and_find_element(ConstructorPageLocators.SAUCE)
        basket = self.wait_and_find_element(ConstructorPageLocators.CONSTRUCTOR_BASKET)
        self.drag_and_drop_element(ingredient, basket)

    @allure.step('Клик по кнопке "Оформить заказ"')
    def click_on_create_order_button(self):
        self.wait_loader(LoaderLocators.LOADER)
        self.wait_and_click_on_element(ConstructorPageLocators.CREATE_ORDER_BUTTON)

    @allure.step('Получить текст уведомления об успешном создании заказа')
    def get_created_order_information(self):
        element = self.wait_and_find_element(ConstructorPageLocators.CREATED_ORDER_INFORMATION)
        return element.text
    
    @allure.step('Собрать и оформить заказ в конструкторе бургеров')
    def create_order(self):
        self.drag_bun_to_basket()
        self.click_on_create_order_button()
        self.click_on_modal_cross_button()

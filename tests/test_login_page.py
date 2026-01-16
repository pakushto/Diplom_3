import allure
from pages.login_page import LoginPage
from pages.password_reset_page import PasswordResetPage
from pages.constructor_page import ConstructorPage
from pages.order_feed_page import OrderFeedPage
from data import Urls

class TestLoginPage:
    @allure.title('Переход на страницу восстановления пароля по кнопке "Восстановить пароль"')
    @allure.description('Нажимаем на кнопку "Восстановить пароль" на странице авторизации и проверяем переход на страницу восстановления пароля')
    def test_password_reset_button_opens_reset_page(self, open_login_page):
        login_page = LoginPage(open_login_page)
        password_reset_page = PasswordResetPage(open_login_page)
        login_page.click_on_password_reset_button()
        current_page_url = password_reset_page.get_password_reset_page_url()

        assert current_page_url == Urls.RESET_PASSWORD_URL

    @allure.title('Переход в конструктор бургеров со страницы авторизации')
    @allure.description('Нажимаем кнопку "Конструктор" на странице авторизации и проверяем, что открывается страница конструктора')
    def test_constructor_button_opens_constructor_page(self, open_login_page):
        login_page = LoginPage(open_login_page)
        constructor_page = ConstructorPage(open_login_page)
        login_page.click_on_constructor_button()
        current_page_url = constructor_page.get_costructor_page_url()

        assert current_page_url == Urls.CONSTRUCTOR_URL
        
    @allure.title('Переход в ленту заказов со страницы авторизации')
    @allure.description('Нажимаем на кнопку "Лента заказов" на странице авторизации и проверяем, что открывается лента заказов')
    def test_feed_button_opens_feed_page(self, open_login_page):
        login_page = LoginPage(open_login_page)
        login_page.click_on_order_feed_button()

        order_feed_page = OrderFeedPage(open_login_page)
        current_page_url = order_feed_page.get_order_feed_page_url()

        assert current_page_url == Urls.ORDER_FEED_URL

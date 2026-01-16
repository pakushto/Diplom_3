import allure
from pages.profile_page import ProfilePage
from pages.constructor_page import ConstructorPage
from pages.order_feed_page import OrderFeedPage
from data import Urls

class TestProfilePage:
    @allure.title('Переход в историю заказов из профиля')
    @allure.description('Открываем профиль пользователя, кликаем "История заказов" и проверяем, что список заказов отображается')
    def test_order_history_button_opens_history_section(self, authorized_user_on_constructor_page, user_with_order):
        constructor_page = ConstructorPage(authorized_user_on_constructor_page)
        constructor_page.click_on_profile_button()
        profile_page = ProfilePage(authorized_user_on_constructor_page)
        profile_page.click_on_order_history_button()

        assert profile_page.has_orders()

    @allure.title('Выход очищает localStorage')
    @allure.description('В профиле нажимаем "Выход" и проверяем, что accessToken и refreshToken удалены из localStorage')
    def test_logout_button_clears_local_storage(self, authorized_user_on_constructor_page):
        constructor_page = ConstructorPage(authorized_user_on_constructor_page)
        constructor_page.click_on_profile_button()

        profile_page = ProfilePage(authorized_user_on_constructor_page)
        profile_page.click_on_logout_button()

        assert profile_page.is_local_storage_access_token_deleted()
        assert profile_page.is_local_storage_refresh_token_deleted()

    @allure.title('Переход в конструктор бургеров из профиля')
    @allure.description('Из профиля нажимаем "Конструктор" и убеждаемся, что открывается страница конструктора')
    def test_constructor_button_opens_constructor_page(self, authorized_user_on_constructor_page):
        constructor_page = ConstructorPage(authorized_user_on_constructor_page)
        profile_page = ProfilePage(authorized_user_on_constructor_page)
        
        constructor_page.click_on_profile_button()
        profile_page.click_on_constructor_button()
        current_page_url = constructor_page.get_costructor_page_url()

        assert current_page_url == Urls.CONSTRUCTOR_URL

    @allure.title('Переход в ленту заказов из профиля')
    @allure.description('Из профиля нажимаем "Лента заказов" и проверяем, что открывается лента заказов')
    def test_constructor_button_opens_order_feed_page(self, authorized_user_on_constructor_page):
        constructor_page = ConstructorPage(authorized_user_on_constructor_page)
        constructor_page.click_on_profile_button()

        profile_page = ProfilePage(authorized_user_on_constructor_page)
        profile_page.click_on_order_feed_button()

        order_feed_page = OrderFeedPage(authorized_user_on_constructor_page)
        current_page_url = order_feed_page.get_order_feed_page_url()

        assert current_page_url == Urls.ORDER_FEED_URL        

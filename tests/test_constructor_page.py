import allure
from pages.constructor_page import ConstructorPage
from pages.profile_page import ProfilePage
from pages.order_feed_page import OrderFeedPage
from data import Urls, ConstructorPageData

class TestConstructorPage:
    @allure.title('Переход в личный кабинет пользователя по кнопке "Личный кабинет"')
    @allure.description('Нажимаем на кнопку "Личный кабинет" на главной странице и проверяем переход на страницу личного кабинета пользователя')
    def test_profile_button_opens_profile_page(self, authorized_user_on_constructor_page):
        constructor_page = ConstructorPage(authorized_user_on_constructor_page)
        profile_page = ProfilePage(authorized_user_on_constructor_page)
        constructor_page.click_on_profile_button()
        current_page_url = profile_page.get_password_reset_page_url()

        assert current_page_url == Urls.PROFILE_URL

    @allure.title('Переход в ленту заказов из конструктора бургеров')
    @allure.description('Нажимаем кнопку "Лента заказов" на странице конструктора и проверяем, что открывается лента заказов')
    def test_feed_button_opens_feed_page(self, open_constructor_page):
        constructor_page = ConstructorPage(open_constructor_page)
        constructor_page.click_on_order_feed_button()

        order_feed_page = OrderFeedPage(open_constructor_page)
        current_page_url = order_feed_page.get_order_feed_page_url()

        assert current_page_url == Urls.ORDER_FEED_URL

    @allure.title('Открытие модалки ингредиента по клику')
    @allure.description('Кликаем по карточке ингредиента и проверяем, что открывается модальное окно с деталями')
    def test_ingredient_modal_opens_on_click(self, open_constructor_page):
        constructor_page = ConstructorPage(open_constructor_page)
        constructor_page.click_on_ingredient()

        ingredient_modal_title = constructor_page.get_ingredient_modal_title()

        assert ingredient_modal_title == ConstructorPageData.INGREDIENT_MODAL_TITLE

    @allure.title('Закрытие модалки ингредиента по крестику')
    @allure.description('Открываем модалку ингредиента и закрываем её через крестик, убеждаясь что окно исчезает')
    def test_ingredient_modal_closes_on_cross_click(self, open_constructor_page):
        constructor_page = ConstructorPage(open_constructor_page)
        constructor_page.click_on_ingredient()
        constructor_page.click_on_modal_cross_button()
        
        assert constructor_page.is_ingredient_modal_not_visible()

    @allure.title('Счетчики ингредиентов увеличиваются при добавлении')
    @allure.description('Перетаскиваем булку и соус в заказ и проверяем, что счетчики на карточках увеличились')
    def test_ingredient_counter_increments_after_add(self, open_constructor_page):
        
        constructor_page = ConstructorPage(open_constructor_page)
        
        bun_count_before = constructor_page.get_bun_count()
        constructor_page.drag_bun_to_basket()
        bun_count_after = constructor_page.get_bun_count()

        sauce_count_before = constructor_page.get_sauce_count()
        constructor_page.drag_sauce_to_basket()
        sauce_count_after = constructor_page.get_sauce_count()
        
        assert bun_count_after - bun_count_before == 2
        assert sauce_count_after - sauce_count_before == 1

    @allure.title('Оформление заказа авторизованным пользователем')
    @allure.description('Авторизуемся, собираем бургер, оформляем заказ и проверяем сообщение об успешном создании')
    def test_authorized_user_can_create_order(self, authorized_user_on_constructor_page):
        constructor_page = ConstructorPage(authorized_user_on_constructor_page)

        constructor_page.drag_bun_to_basket()
        constructor_page.drag_sauce_to_basket()
        constructor_page.click_on_create_order_button()
        created_order_information = constructor_page.get_created_order_information()

        assert created_order_information == ConstructorPageData.CREATED_ORDER_INFORMATION


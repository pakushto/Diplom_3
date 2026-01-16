import allure
from pages.order_feed_page import OrderFeedPage
from pages.constructor_page import ConstructorPage
from pages.profile_page import ProfilePage
from data import Urls, OrderFeedPageData





class TestOrderFeedPage:
    @allure.title('Переход в конструктор бургеров из ленты заказов')
    @allure.description('На странице ленты кликаем "Конструктор" и проверяем, что открывается страница конструктора')
    def test_constructor_button_opens_constructor_page(self, open_order_feed_page):
        order_feed_page = OrderFeedPage(open_order_feed_page)
        order_feed_page.click_on_constructor_button()

        constructor_page = ConstructorPage(open_order_feed_page)        
        current_page_url = constructor_page.get_costructor_page_url()    

        assert current_page_url == Urls.CONSTRUCTOR_URL

    @allure.title('Открытие модалки деталей заказа из ленты')
    @allure.description('Кликаем на последний заказ в ленте и убеждаемся, что открывается модальное окно с составом')
    def test_order_detail_modal_opens_on_click(self, open_order_feed_page):
        order_feed_page = OrderFeedPage(open_order_feed_page)
        order_feed_page.click_on_last_order()
        composition_title = order_feed_page.get_composition_title()
        
        assert composition_title == OrderFeedPageData.COMPOSITION_TITLE
        

    @allure.title('Заказ пользователя отображается в ленте')
    @allure.description('Создаем заказ через профиль пользователя и проверяем, что его номер присутствует в ленте заказов')
    def test_user_order_appears_in_feed_list(self, authorized_user_on_constructor_page, user_with_order):
        constructor_page = ConstructorPage(authorized_user_on_constructor_page)
        constructor_page.click_on_profile_button()
        profile_page = ProfilePage(authorized_user_on_constructor_page)
        profile_page.click_on_order_history_button()
        user_order_id = profile_page.get_order_id()
        profile_page.click_on_order_feed_button()
        order_feed_page = OrderFeedPage(authorized_user_on_constructor_page)

        assert order_feed_page.has_user_order(user_order_id)

    @allure.title('Созданный заказ отображается в разделе "В работе"')
    @allure.description('После оформления заказа проверяем, что его номер появляется в колонке "В работе"')
    def test_created_order_shown_in_work_section(self, authorized_user_on_order_feed_page, user_with_order):
        order_feed_page = OrderFeedPage(authorized_user_on_order_feed_page)

        assert order_feed_page.is_order_in_work(user_with_order)

    @allure.title('Счетчик всех заказов увеличивается после создания заказа')
    @allure.description('Запоминаем значение счетчика всех заказов и после создания заказа ожидаем, что число увеличится')
    def test_total_orders_count_increases_after_creation(self, authorized_user_on_order_feed_page):
        order_feed_page = OrderFeedPage(authorized_user_on_order_feed_page)
        total_orders_before = order_feed_page.get_total_orders_all_time()
        order_feed_page.click_on_constructor_button()
        constructor_page = ConstructorPage(authorized_user_on_order_feed_page)
        
        constructor_page.create_order()
        constructor_page.click_on_order_feed_button()
        total_orders_after = order_feed_page.get_total_orders_all_time()

        assert total_orders_after > total_orders_before

    @allure.title('Счетчик заказов за сегодня увеличивается после создания заказа')
    @allure.description('Запоминаем значение счетчика заказов за сегодня и после создания заказа ожидаем, что число увеличится')
    def test_today_orders_count_increases_after_creation(self, authorized_user_on_order_feed_page):
        order_feed_page = OrderFeedPage(authorized_user_on_order_feed_page)
        orders_before = order_feed_page.get_total_orders_today()
        
        order_feed_page.click_on_constructor_button()
        constructor_page = ConstructorPage(authorized_user_on_order_feed_page)
        constructor_page.create_order()

        constructor_page.click_on_order_feed_button()
        orders_after = order_feed_page.get_total_orders_today()

        assert orders_after > orders_before
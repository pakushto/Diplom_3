import allure
from pages.password_reset_page import PasswordResetPage
from pages.constructor_page import ConstructorPage
from pages.order_feed_page import OrderFeedPage
from data import PasswordResetPageData, Urls
from helper import UserFactory

class TestPasswordResetPage:
    @allure.title('Открытие формы смены пароля после отправки email')
    @allure.description('Вводим email на странице восстановления, жмем "Восстановить" и проверяем появление полей для пароля и кода')
    def test_reset_form_appears_after_email_submit(self, open_password_reset_page):
        password_reset_page = PasswordResetPage(open_password_reset_page)
        password_reset_page.set_email(UserFactory.random_email())
        password_reset_page.click_on_reset_button()

        password_input_label = password_reset_page.get_password_input_label()
        code_input_label = password_reset_page.get_code_input_label()
        
        assert password_input_label == PasswordResetPageData.PASSWORD_INPUT_LABEL
        assert code_input_label == PasswordResetPageData.CODE_INPUT_LABEL


    @allure.title('Активация поля пароля по кнопке показа пароля')
    @allure.description('После запроса смены пароля кликаем на иконку отображения пароля и убеждаемся, что поле становится активным')
    def test_password_field_activates_after_visibility_toggle(self, open_password_reset_page):
        password_reset_page = PasswordResetPage(open_password_reset_page)
        password_reset_page.set_email(UserFactory.random_email())
        password_reset_page.click_on_reset_button()

        password_reset_page.click_on_visibility_button()

        assert password_reset_page.is_password_field_active()

    @allure.title('Переход в конструктор бургеров со страницы восстановления пароля')
    @allure.description('На странице восстановления пароля нажимаем "Конструктор" и проверяем, что открывается страница конструктора')
    def test_constructor_button_opens_constructor_page(self, open_password_reset_page):
        reset_page = PasswordResetPage(open_password_reset_page)
        constructor_page = ConstructorPage(open_password_reset_page)
        reset_page.click_on_constructor_button()
        current_page_url = constructor_page.get_costructor_page_url()

        assert current_page_url == Urls.CONSTRUCTOR_URL

    @allure.title('Переход в ленту заказов со страницы восстановления пароля')
    @allure.description('На странице восстановления пароля нажимаем "Лента заказов" и проверяем, что открывается лента заказов')
    def test_feed_button_opens_feed_page(self, open_password_reset_page):
        password_reset_page = PasswordResetPage(open_password_reset_page)
        password_reset_page.click_on_order_feed_button()

        order_feed_page = OrderFeedPage(open_password_reset_page)
        current_page_url = order_feed_page.get_order_feed_page_url()

        assert current_page_url == Urls.ORDER_FEED_URL

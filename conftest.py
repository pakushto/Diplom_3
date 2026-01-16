import pytest
from selenium import webdriver
from data import Urls
from api.burger_api import UserApi, IngredientApi, OrderApi
from helper import UserFactory, OrderFactory


@pytest.fixture(scope='function', params=['firefox', 'chrome'])
def driver(request):
    browser = None
    
    if request.param == 'chrome':
        browser = webdriver.Chrome()
    elif request.param == 'firefox':
        browser = webdriver.Firefox()
    
    yield browser

    browser.quit()

@pytest.fixture(scope='function')
def open_login_page(driver):
    driver.get(Urls.LOGIN_URL)
    return driver

@pytest.fixture(scope='function')
def open_password_reset_page(driver):
    driver.get(Urls.RESET_PASSWORD_URL)
    return driver

@pytest.fixture(scope='function')
def open_constructor_page(driver):
    driver.get(Urls.CONSTRUCTOR_URL)
    return driver

@pytest.fixture(scope='function')
def open_order_feed_page(driver):
    driver.get(Urls.ORDER_FEED_URL)
    return driver

@pytest.fixture(scope='function')
def create_user():
    body = UserFactory.default_body_with_random_params()
    response = UserApi.create_user(body=body)
    access_token = response.json()["accessToken"]
    refresh_token = response.json()["refreshToken"]

    yield {
        "accessToken": access_token,
        "refreshToken": refresh_token
    }

    UserApi.delete_user(access_token=access_token)

@pytest.fixture(scope='function')
def authorized_user(driver, create_user):
    access_token = create_user["accessToken"]
    refresh_token = create_user["refreshToken"]
    driver.execute_script(f"window.localStorage.setItem('accessToken', '{access_token}');")
    driver.execute_script(f"window.localStorage.setItem('refreshToken', '{refresh_token}');")
    driver.refresh()
    return driver

@pytest.fixture(scope='function')
def authorized_user_on_constructor_page(open_constructor_page, authorized_user):
    return authorized_user

@pytest.fixture(scope='function')
def authorized_user_on_order_feed_page(open_order_feed_page, authorized_user):
    return authorized_user

@pytest.fixture(scope='function')
def ingredient_list():
    response = IngredientApi.get_ingedients()
    ingredient_list = [item["_id"] for item in response.json()["data"]]
    return ingredient_list

@pytest.fixture(scope='function')
def user_with_order(create_user, ingredient_list):
    body = OrderFactory.order_body_with_ingredients(ingredient_list)
    response = OrderApi.create_order(body, create_user['accessToken'])
    order_id = response.json()["order"]["number"]
    return int(order_id)

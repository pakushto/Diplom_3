class Urls:
    STELLAR_BURGERS_URL = "https://stellarburgers.education-services.ru"
    CONSTRUCTOR_URL = STELLAR_BURGERS_URL + "/"
    LOGIN_URL = STELLAR_BURGERS_URL + "/login"
    RESET_PASSWORD_URL = STELLAR_BURGERS_URL + "/forgot-password"
    PROFILE_URL = STELLAR_BURGERS_URL + "/account/profile"
    ORDER_FEED_URL = STELLAR_BURGERS_URL + "/feed"
    

    CREATE_USER_URL = STELLAR_BURGERS_URL + "/api/auth/register"
    DELETE_USER_URL = STELLAR_BURGERS_URL + "/api/auth/user"
    GET_INGREDIENTS_URL = STELLAR_BURGERS_URL + "/api/ingredients"    
    CREATE_ORDER_URL = STELLAR_BURGERS_URL + "/api/orders"

class Config:
    DEFAULT_TIMEOUT = 10

class TestData:
    EMAIL = "gabalilo@denipl.com"
    PASSWORD = "Tt123123"

class PasswordResetPageData:
    PASSWORD_INPUT_LABEL = "Пароль"
    CODE_INPUT_LABEL = "Введите код из письма"
    ACTIVE_INPUT_CLASS = "input_status_active"

class ConstructorPageData:
    INGREDIENT_MODAL_TITLE = "Детали ингредиента"
    CREATED_ORDER_INFORMATION = "Ваш заказ начали готовить"

class OrderFeedPageData:
    COMPOSITION_TITLE = "Cостав"
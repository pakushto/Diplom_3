from selenium.webdriver.common.by import By

class OrderFeedPageLocators:
    ORDER_FEED_TITLE = (By.XPATH, "//h1[contains(text(), 'Лента заказов')]")
    LAST_ORDER = (By.XPATH, "//li[contains(@class,'OrderHistory_listItem')][1]")
    COMPOSITION_TITLE = (By.XPATH, "//p[contains(.,'Cостав')]")
    USER_ORDER = (By.XPATH, "//p[contains(@class, 'text_type_digits-default') and contains(text(), '{user_order_id}')]")
    TOTAL_ORDERS_ALL_TIME = (By.XPATH, "//p[contains(text(), 'Выполнено за все время')]/following-sibling::p[contains(@class, 'OrderFeed_number')]")
    TOTAL_ORDERS_TODAY = (By.XPATH, "//p[contains(text(), 'Выполнено за сегодня')]/following-sibling::p[contains(@class, 'OrderFeed_number')]")
    ORDER_IN_WORK = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderListReady')]//li[contains(.,'{user_order_id}')]")
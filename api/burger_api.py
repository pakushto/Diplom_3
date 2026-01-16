import requests
import allure
from data import Urls


class UserApi:
    @staticmethod
    @allure.step("Создание пользователя")
    def create_user(body: dict):
        return requests.post(Urls.CREATE_USER_URL, json=body)
    
    @staticmethod
    @allure.step("Удаление пользователя")
    def delete_user(access_token: str):
        headers = {
            "Authorization": access_token
        }
        
        return requests.delete(Urls.DELETE_USER_URL, headers=headers)

class IngredientApi:
    @staticmethod
    @allure.step("Получение списка ингридиентов")
    def get_ingedients():
        return requests.get(Urls.GET_INGREDIENTS_URL)

class OrderApi:
    @staticmethod
    @allure.step("Создание заказа")
    def create_order(body, access_token):
        headers = {
            "Authorization": access_token
        }
        return requests.post(Urls.CREATE_ORDER_URL, headers=headers, json=body)
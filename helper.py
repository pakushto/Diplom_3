from faker import Faker
from random import randint


class UserFactory:
    @staticmethod
    def random_email():
        faker = Faker()
        return faker.email(domain='stellarburgers.com')
    
    @staticmethod
    def default_body_with_random_params():
        faker = Faker()
        return {
            "email": faker.email(domain='stellarburgers.com'),
            "password": faker.password(),
            "name": faker.user_name() + str(randint(100, 999))
        }

class OrderFactory:
    @staticmethod
    def order_body_with_ingredients(ingredient_list):
        return {
            "ingredients": ingredient_list[:3]
        }
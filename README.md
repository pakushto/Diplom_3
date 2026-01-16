# Diplom_3

UI/functional автотесты для Stellar Burgers (https://stellarburgers.education-services.ru):
- Selenium + pytest + Allure
- Page Object для основных страниц (constructor/login/password reset/profile/order feed)
- API-слой для подготовки данных (создание/авторизация/удаление пользователя, получение ингредиентов, создание заказа)

## Структура
- pages/ — Page Object классы
- locators/ — локаторы для страниц
- api/burger_api.py — обёртки над REST-методами
- helper.py — фабрики данных (пользователь, заказ)
- conftest.py — фикстуры pytest (браузер, навигация, авторизация, данные)
- tests/ — набор тестов по страницам
- data.py — базовые URL/константы
- allure_results/ — каталог для артефактов Allure (создаётся при запуске)

## Требования
- Python 3.13+
- Chrome и/или Firefox + совместимые вебдрайверы в PATH
- Зависимости из `requirements.txt`

## Установка
```bash
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
pip install -r requirements.txt

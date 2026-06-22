import allure
from helpers import send_create_order_request
from errors import EMPTY_INGREDIENT_ERROR

class TestOrderCreate:

    @allure.title('Проверка успешного создания заказа без авторизации')
    @allure.description('Отправляем запрос и проверяем статус и содержимое ответа')
    def test_create_order_without_authorization_success(self, ingredient):
        payload = {'ingredients': [ingredient, ingredient]}

        response = send_create_order_request(payload)
        response_data = response.json()

        assert response.status_code == 200
        assert response_data['success'] == True
        assert 'name' in response_data
        assert 'order' in response_data
        assert 'number' in response_data['order']

    @allure.title('Проверка успешного создания заказа с авторизацией')
    @allure.description('Отправляем запрос и проверяем статус и содержимое ответа')
    def test_create_order_with_authorization_success(self, ingredient, registered_user):
        payload = {'ingredients': [ingredient, ingredient]}
        access_token = registered_user['accessToken']

        response = send_create_order_request(payload, access_token)
        response_data = response.json()

        assert response.status_code == 200
        assert response_data['success'] == True
        assert 'name' in response_data
        assert 'order' in response_data
        assert 'ingredients' in response_data['order']
        assert '_id' in response_data['order']
        assert 'owner' in response_data['order']
        assert 'status' in response_data['order']
        assert 'name' in response_data['order']
        assert 'createdAt' in response_data['order']
        assert 'updatedAt' in response_data['order']
        assert 'number' in response_data['order']
        assert 'price' in response_data['order']

    @allure.title('Проверка неуспешного создания заказа без ингредиентов')
    @allure.description('Отправляем запрос и проверяем статус и содержимое ответа')
    def test_create_order_without_ingredients_failed(self):
        payload = {'ingredients': []}

        response = send_create_order_request(payload)
        response_data = response.json()

        assert response.status_code == 400
        assert response_data['message'] == EMPTY_INGREDIENT_ERROR

    @allure.title('Проверка неуспешного создания заказа с невалидным хешем ингредиентов')
    @allure.description('Отправляем запрос и проверяем статус и содержимое ответа')
    def test_create_order_invalid_ingredients_failed(self):
        payload = {'ingredients': ['invalid_ingredient', 'invalid_ingredient']}

        response = send_create_order_request(payload)

        assert response.status_code == 500

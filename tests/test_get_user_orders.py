import allure
from helpers import send_create_order_request, send_get_user_orders_request
from errors import USER_UNAUTHORISED_ERROR

class TestGetUserOrders:

    @allure.title('Проверка успешного получения заказов пользователя')
    @allure.description('Отправляем запрос и проверяем статус и содержимое ответа')
    def test_get_user_orders_success(self, registered_user, ingredient):
        access_token = registered_user['accessToken']
        create_order_payload = {'ingredients': [ingredient, ingredient]}
        
        send_create_order_request(create_order_payload, access_token)

        response =  send_get_user_orders_request(access_token)
        response_data = response.json()

        assert response.status_code == 200
        assert response_data['success'] == True
        assert 'orders' in response_data
        assert 'total' in response_data
        assert 'totalToday' in response_data

    @allure.title('Проверка неуспешного получения заказов неавторизованного пользователя')
    @allure.description('Отправляем запрос и проверяем статус и содержимое ответа')
    def test_get_user_orders_unauthoruzed_failed(self, registered_user, ingredient):
        access_token = registered_user['accessToken']
        create_order_payload = {'ingredients': [ingredient, ingredient]}
        
        send_create_order_request(create_order_payload, access_token)

        response =  send_get_user_orders_request()
        response_data = response.json()

        assert response.status_code == 401
        assert response_data['success'] == False
        assert response_data['message'] == USER_UNAUTHORISED_ERROR

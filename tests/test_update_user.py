import pytest
import allure
from helpers import send_update_user_data_request
from data import payload_for_update_user_data
from errors import USER_UNAUTHORISED_ERROR

class TestUpdateUserData:

    @allure.title('Проверка успешного обновления данных пользователя')
    @allure.description('Отправляем запрос и проверяем статус и содержимое ответа')
    @pytest.mark.parametrize('payload', payload_for_update_user_data)
    def test_login_user_success(self, payload, registered_user):
        access_token = registered_user['accessToken']

        response = send_update_user_data_request(payload, access_token)
        response_data = response.json()

        assert response.status_code == 200
        assert response_data['success'] == True
        assert 'user' in response_data

    @allure.title('Проверка неуспешного обновления данных пользователя, когда не передан accessToken')
    @allure.description('Отправляем запрос и проверяем статус и содержимое ответа')
    @pytest.mark.parametrize('payload', payload_for_update_user_data)
    def test_login_user_without_acces_token_failed(self, payload, registered_user):

        response = send_update_user_data_request(payload)
        response_data = response.json()

        assert response.status_code == 401
        assert response_data['success'] == False
        assert response_data['message'] == USER_UNAUTHORISED_ERROR

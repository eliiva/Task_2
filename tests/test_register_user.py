import pytest
import allure
from helpers import send_register_user_request, generate_new_user_data
from data import wrong_payload_for_register
from errors import USER_EXIST_ERROR, MISSING_REGISTER_PARAMS_ERROR

class TestRegisterUser:

    @allure.title('Проверка успешного создания пользователя')
    @allure.description('Отправляем запрос и проверяем статус и содержимое ответа')
    def test_register_user_success(self, tokens_for_delete):
        payload = generate_new_user_data()

        response = send_register_user_request(payload)
        tokens_for_delete.append(response.json()['accessToken'])
        response_data = response.json()

        assert response.status_code == 200
        assert response_data['success'] == True
        assert 'accessToken' in response_data
        assert 'refreshToken' in response_data

    @allure.title('Проверка неуспешного создания пользователя, когда такой пользователь существует')
    @allure.description('Отправляем запрос и проверяем статус и содержимое ответа')
    def test_register_user_with_exist_data_failed(self, registered_user):

        payload = {
            'email': registered_user['email'],
            'password': registered_user['password'],
            'name': registered_user['name']
        }

        response = send_register_user_request(payload)
        response_data = response.json()

        assert response.status_code == 403
        assert response_data['success'] == False
        assert response_data['message'] == USER_EXIST_ERROR

    @allure.title('Проверка неуспешного создания пользователя, когда не переданы обязательные параметры')
    @allure.description('Отправляем запрос и проверяем статус и содержимое ответа')
    @pytest.mark.parametrize('payload', wrong_payload_for_register)
    def test_register_user_missing_parameters_failed(self, payload):
        response = send_register_user_request(payload)
        response_data = response.json()

        assert response.status_code == 403
        assert response_data['success'] == False
        assert response_data['message'] == MISSING_REGISTER_PARAMS_ERROR

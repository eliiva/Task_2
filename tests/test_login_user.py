import allure
from helpers import send_login_user_request
from utils import generate_random_string
from errors import WRONG_EMAIL_PASSWORD_ERROR

class TestLoginUser:
    
    @allure.title('Проверка успешного логина пользователя')
    @allure.description('Отправляем запрос и проверяем статус и содержимое ответа')
    def test_login_user_success(self, registered_user):
        payload = {
            'email': registered_user['email'],
            'password': registered_user['password']
        }

        response = send_login_user_request(payload)
        response_data = response.json()

        assert response.status_code == 200
        assert response_data['success'] == True
        assert 'accessToken' in response_data
        assert 'refreshToken' in response_data

    @allure.title('Проверка неуспешного логина пользователя с неверным паролем')
    @allure.description('Отправляем запрос и проверяем статус и содержимое ответа')
    def test_login_user_wrong_password_failed(self, registered_user):
        payload = {
            'email': registered_user['email'],
            'password': generate_random_string(10)
        }

        response = send_login_user_request(payload)
        response_data = response.json()

        assert response.status_code == 401
        assert response_data['success'] == False
        assert response_data['message'] == WRONG_EMAIL_PASSWORD_ERROR

    @allure.title('Проверка неуспешного логина пользователя когда не передан пароль')
    @allure.description('Отправляем запрос и проверяем статус и содержимое ответа')
    def test_login_user_missing_password_failed(self, registered_user):
        payload = {
            'email': registered_user['email']
        }

        response = send_login_user_request(payload)
        response_data = response.json()

        assert response.status_code == 401
        assert response_data['success'] == False
        assert response_data['message'] == WRONG_EMAIL_PASSWORD_ERROR

    @allure.title('Проверка неуспешного логина пользователя когда не передан логин')
    @allure.description('Отправляем запрос и проверяем статус и содержимое ответа')
    def test_login_user_missing_login_failed(self, registered_user):
        payload = {
            'password': registered_user['password']
        }

        response = send_login_user_request(payload)
        response_data = response.json()

        assert response.status_code == 401
        assert response_data['success'] == False
        assert response_data['message'] == WRONG_EMAIL_PASSWORD_ERROR

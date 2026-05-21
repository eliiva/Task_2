import allure
import requests
from urls import base_url
from utils import generate_random_string

@allure.step('Генерируем набор данных для тестового пользователя')
def generate_new_user_data():
    payload = {
        "email": f'{generate_random_string(10)}@testmail.com',
        "password": generate_random_string(10),
        "name": generate_random_string(10)
    }

    return payload

@allure.step('Отправляем запрос на создание пользователя и возвращаем ответ')
def send_register_user_request(payload):
    headers = {
        'Content-Type': 'application/json'
    }
    response = requests.post(f'{base_url}/auth/register', json=payload, headers=headers)

    return response

@allure.step('Создаём тестового пользователя и возвращаем его данные')
def register_user_and_return_user_data():
    user_data = {}
    payload = generate_new_user_data()

    register_user_response = send_register_user_request(payload)

    user_data['email'] = payload['email']
    user_data['password'] = payload['password']
    user_data['name'] = payload['name']
    user_data['accessToken'] = register_user_response.json()['accessToken']

    return user_data

@allure.step('Удаляем тестового пользователя')
def delete_user(access_token):
    headers = {
        'Content-Type': 'application/json',
        'Authorization': access_token
    }
    requests.delete(f'{base_url}/auth/user')

@allure.step('Отправляем запрос на логин пользователя и возвращаем ответ')
def send_login_user_request(payload):
    headers = {
        'Content-Type': 'application/json'
    }
    response = requests.post(f'{base_url}/auth/login', json=payload, headers=headers)

    return response

@allure.step('Отправляем запрос на изменение данных пользователя и возвращаем ответ')
def send_update_user_data_request(payload, access_token=None):
    headers = {
        'Content-Type': 'application/json'
    }
    if access_token:
        headers['Authorization'] = access_token

    response = requests.patch(f'{base_url}/auth/user', json=payload, headers=headers)

    return response

@allure.step('Отправляем запрос на получение списка ингредиентов и возвращаем ответ')
def send_get_ingredients_request():
    headers = {
        'Content-Type': 'application/json'
    }

    response = requests.get(f'{base_url}/ingredients', headers=headers)

    return response.json().get('data')

@allure.step('Отправляем запрос на создание заказа и возвращаем ответ')
def send_create_order_request(payload, access_token=None):
    headers = {
        'Content-Type': 'application/json'
    }
    if access_token:
        headers['Authorization'] = access_token

    response = requests.post(f'{base_url}/orders', json=payload, headers=headers)

    return response

@allure.step('Отправляем запрос на получение списка заказов пользователя и возвращаем ответ')
def send_get_user_orders_request(access_token=None):
    headers = {
        'Content-Type': 'application/json'
    }
    if access_token:
        headers['Authorization'] = access_token

    response = requests.get(f'{base_url}/orders', headers=headers)

    return response

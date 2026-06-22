import pytest
from helpers import register_user_and_return_user_data, delete_user, send_get_ingredients_request
import random

@pytest.fixture(scope="function")
def registered_user():
    user_data = register_user_and_return_user_data()
    access_token = user_data['accessToken']
    
    yield user_data

    delete_user(access_token)

@pytest.fixture(scope="function")
def tokens_for_delete():
    access_tokens = []
    
    yield access_tokens

    if access_tokens:
        token = access_tokens[0]
        delete_user(token)

@pytest.fixture(scope="function")
def ingredient():
    ingredients_list = send_get_ingredients_request()
    ingredient = random.choice(ingredients_list)

    return ingredient
    
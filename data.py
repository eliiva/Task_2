from utils import generate_random_string

wrong_payload_for_register = [
    {
        "password": generate_random_string(10),
        "name": generate_random_string(10)
    },
    {
        "email": f'{generate_random_string(10)}@testmail.com',
        "name": generate_random_string(10)
    },
    {
        "email": f'{generate_random_string(10)}@testmail.com',
        "password": generate_random_string(10)
    }
]

payload_for_update_user_data = [
    {
        "email": f'{generate_random_string(10)}@testmail.com',
        "name": generate_random_string(10)
    },
    {
        "email": f'{generate_random_string(10)}@testmail.com'
    },
    {
        "name": generate_random_string(10)
    }
]

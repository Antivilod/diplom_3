import requests
import random
import string
from data import API_REGISTER, API_USER

def generate_random_string(length=10):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))

def create_user_via_api():
    email = f"test_{generate_random_string(8)}@yandex.ru"
    password = generate_random_string(10)
    name = generate_random_string(8)
    payload = {
        "email": email,
        "password": password,
        "name": name
    }
    response = requests.post(API_REGISTER, json=payload)
    if response.status_code == 200:
        data = response.json()
        return {
            "email": email,
            "password": password,
            "name": name,
            "access_token": data.get("accessToken")
        }
    else:
        return None

def delete_user_via_api(access_token):
    headers = {"Authorization": access_token}
    requests.delete(API_USER, headers=headers)
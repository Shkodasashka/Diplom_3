import allure
import random
import string


class Createnewuser:
    @staticmethod
    @allure.step('Генерация данных для нового пользователя')
    def create_new_user():
        def generate_random_string(length):
            letters = string.ascii_lowercase
            random_string = ''.join(random.choice(letters) for i in range(length))
            return random_string
        email = f'{generate_random_string(5)}@{generate_random_string(5)}.ru'
        password = generate_random_string(10)
        name = generate_random_string(10)
        payload = {
            "email": email,
            "password": password,
            "name": name
            }
        return payload


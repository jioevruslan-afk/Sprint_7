import uuid

import allure
import pytest

from data import Messages
from helpers import login_courier


@allure.feature("Курьер")
@allure.story("Авторизация курьера")
class TestCourierLogin:
    @allure.title("Курьер может авторизоваться")
    def test_login_courier_returns_id(self, courier):
        response = login_courier(courier["payload"])

        assert response.status_code == 200
        assert isinstance(response.json()["id"], int)

    @pytest.mark.parametrize("missing_field", ["login"])
    @allure.title("Нельзя авторизоваться без обязательного поля: {missing_field}")
    def test_login_without_required_field_returns_bad_request(self, courier, missing_field):
        credentials = {
            "login": courier["payload"]["login"],
            "password": courier["payload"]["password"],
        }
        credentials.pop(missing_field)

        response = login_courier(credentials)

        assert response.status_code == 400
        assert response.json()["message"] == Messages.NOT_ENOUGH_LOGIN_DATA

    @pytest.mark.parametrize("incorrect_field", ["login", "password"])
    @allure.title("Нельзя авторизоваться с неверным полем: {incorrect_field}")
    def test_login_with_incorrect_credentials_returns_not_found(self, courier, incorrect_field):
        credentials = {
            "login": courier["payload"]["login"],
            "password": courier["payload"]["password"],
        }
        credentials[incorrect_field] = f"wrong-{uuid.uuid4().hex}"

        response = login_courier(credentials)

        assert response.status_code == 404
        assert response.json()["message"] == Messages.ACCOUNT_NOT_FOUND

    @allure.title("Нельзя авторизоваться под несуществующим курьером")
    def test_login_nonexistent_courier_returns_not_found(self):
        response = login_courier(
            {"login": f"missing-{uuid.uuid4().hex}", "password": "missing-password"}
        )

        assert response.status_code == 404
        assert response.json()["message"] == Messages.ACCOUNT_NOT_FOUND

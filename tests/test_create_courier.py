import allure
import pytest

from data import Messages
from helpers import create_courier, generate_courier_data


@allure.feature("Курьер")
@allure.story("Создание курьера")
class TestCreateCourier:
    @allure.title("Курьера можно создать")
    def test_create_courier_returns_ok(self, courier_factory):
        created = courier_factory()

        assert created["response"].status_code == 201
        assert created["response"].json() == {"ok": True}

    @allure.title("Нельзя создать двух курьеров с одинаковым логином")
    def test_create_duplicate_courier_returns_conflict(self, courier_factory):
        created = courier_factory()

        response = create_courier(created["payload"])

        assert response.status_code == 409
        assert response.json()["message"] == Messages.COURIER_ALREADY_EXISTS

    @pytest.mark.parametrize("missing_field", ["login", "password"])
    @allure.title("Нельзя создать курьера без обязательного поля: {missing_field}")
    def test_create_courier_without_required_field_returns_bad_request(self, missing_field):
        payload = generate_courier_data()
        payload.pop(missing_field)

        response = create_courier(payload)

        assert response.status_code == 400
        assert response.json()["message"] == Messages.NOT_ENOUGH_CREATE_DATA

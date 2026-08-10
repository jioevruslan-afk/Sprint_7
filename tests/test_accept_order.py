import allure

from data import Messages
from helpers import accept_order


@allure.feature("Заказ")
@allure.story("Принятие заказа")
class TestAcceptOrder:
    @allure.title("Курьер может принять заказ")
    def test_accept_order_returns_ok(self, courier, order):
        response = accept_order(order["id"], courier["id"])

        assert response.status_code == 200
        assert response.json() == {"ok": True}

    @allure.title("Нельзя принять заказ без id курьера")
    def test_accept_order_without_courier_id_returns_bad_request(self, order):
        response = accept_order(order["id"])

        assert response.status_code == 400
        assert response.json()["message"] == Messages.NOT_ENOUGH_SEARCH_DATA

    @allure.title("Нельзя принять заказ с неверным id курьера")
    def test_accept_order_with_invalid_courier_id_returns_not_found(self, order):
        response = accept_order(order["id"], 999_999_999)

        assert response.status_code == 404
        assert response.json()["message"] == Messages.COURIER_ID_NOT_EXIST

    @allure.title("Нельзя принять заказ без id заказа")
    def test_accept_order_without_order_id_returns_not_found(self, courier):
        response = accept_order(courier_id=courier["id"])

        assert response.status_code == 404
        assert response.json()["message"] == Messages.NOT_FOUND

    @allure.title("Нельзя принять заказ с неверным id заказа")
    def test_accept_order_with_invalid_order_id_returns_not_found(self, courier):
        response = accept_order(999_999_999, courier["id"])

        assert response.status_code == 404
        assert response.json()["message"] == Messages.ORDER_ID_NOT_EXIST

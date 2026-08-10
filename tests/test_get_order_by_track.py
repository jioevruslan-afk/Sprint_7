import allure

from data import Messages
from helpers import get_order_by_track


@allure.feature("Заказ")
@allure.story("Получение заказа по номеру")
class TestGetOrderByTrack:
    @allure.title("Можно получить заказ по его track")
    def test_get_order_by_track_returns_order(self, order):
        response = get_order_by_track(order["track"])

        assert response.status_code == 200
        assert isinstance(response.json()["order"], dict)
        assert response.json()["order"]["track"] == order["track"]

    @allure.title("Запрос без номера заказа возвращает ошибку")
    def test_get_order_without_track_returns_bad_request(self):
        response = get_order_by_track()

        assert response.status_code == 400
        assert response.json()["message"] == Messages.NOT_ENOUGH_SEARCH_DATA

    @allure.title("Запрос с несуществующим номером заказа возвращает ошибку")
    def test_get_nonexistent_order_returns_not_found(self):
        response = get_order_by_track(999_999_999)

        assert response.status_code == 404
        assert response.json()["message"] == Messages.ORDER_NOT_FOUND

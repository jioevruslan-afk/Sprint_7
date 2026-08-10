import allure

from data import Messages
from helpers import delete_courier


@allure.feature("Курьер")
@allure.story("Удаление курьера")
class TestDeleteCourier:
    @allure.title("Курьера можно удалить")
    def test_delete_courier_returns_ok(self, courier):
        response = delete_courier(courier["id"])

        assert response.status_code == 200
        assert response.json() == {"ok": True}

    @allure.title("Запрос на удаление без id возвращает ошибку")
    def test_delete_courier_without_id_returns_not_found(self):
        response = delete_courier()

        assert response.status_code == 404
        assert response.json()["message"] == Messages.NOT_FOUND

    @allure.title("Запрос на удаление с несуществующим id возвращает ошибку")
    def test_delete_nonexistent_courier_returns_not_found(self):
        response = delete_courier(999_999_999)

        assert response.status_code == 404
        assert response.json()["message"] == Messages.COURIER_NOT_FOUND

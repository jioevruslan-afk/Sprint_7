import allure

from helpers import get_orders


@allure.feature("Заказ")
@allure.story("Список заказов")
class TestOrdersList:
    @allure.title("В ответе возвращается список заказов")
    def test_get_orders_returns_orders_list(self):
        response = get_orders(params={"limit": 1, "page": 0})

        assert response.status_code == 200
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)

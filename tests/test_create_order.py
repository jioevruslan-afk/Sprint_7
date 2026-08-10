import allure
import pytest

from data import ORDER_DATA


@allure.feature("Заказ")
@allure.story("Создание заказа")
class TestCreateOrder:
    @pytest.mark.parametrize(
        "colors",
        [
            pytest.param(["BLACK"], id="black"),
            pytest.param(["GREY"], id="grey"),
            pytest.param(["BLACK", "GREY"], id="both_colors"),
            pytest.param(None, id="without_color"),
        ],
    )
    @allure.title("Заказ можно создать с вариантом цвета: {colors}")
    def test_create_order_with_color_variants_returns_track(self, order_factory, colors):
        payload = ORDER_DATA.copy()
        if colors is not None:
            payload["color"] = colors

        created = order_factory(payload)

        assert created["response"].status_code == 201
        assert isinstance(created["response"].json()["track"], int)

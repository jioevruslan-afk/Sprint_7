import allure
import pytest
import requests

from data import ORDER_DATA
from helpers import (
    cancel_order,
    create_courier,
    create_order,
    delete_courier,
    finish_order,
    generate_courier_data,
    get_order_by_track,
    login_courier,
)


@pytest.fixture
def courier_factory():
    created_courier_ids = []

    def _create(payload=None):
        courier_payload = payload or generate_courier_data()
        response = create_courier(courier_payload)
        result = {"payload": courier_payload, "response": response, "id": None}

        if response.status_code == 201:
            login_response = login_courier(courier_payload)
            if login_response.status_code == 200:
                result["id"] = login_response.json()["id"]
                created_courier_ids.append(result["id"])

        return result

    yield _create

    with allure.step("Удалить курьеров, созданных тестом"):
        for courier_id in reversed(created_courier_ids):
            try:
                delete_courier(courier_id)
            except requests.RequestException:
                pass


@pytest.fixture
def courier(courier_factory):
    created = courier_factory()
    if created["response"].status_code != 201 or created["id"] is None:
        pytest.fail(
            "Не удалось подготовить курьера: "
            f"{created['response'].status_code} {created['response'].text}"
        )
    return created


@pytest.fixture
def order_factory():
    created_orders = []

    def _create(payload=None):
        order_payload = payload or ORDER_DATA.copy()
        response = create_order(order_payload)
        result = {
            "payload": order_payload,
            "response": response,
            "track": None,
            "id": None,
        }

        if response.status_code == 201:
            result["track"] = response.json()["track"]
            lookup_response = get_order_by_track(result["track"])
            if lookup_response.status_code == 200:
                result["id"] = lookup_response.json()["order"]["id"]
            created_orders.append(result)

        return result

    yield _create

    with allure.step("Очистить заказы, созданные тестом"):
        for created in reversed(created_orders):
            try:
                cancel_response = cancel_order(created["track"])
                if cancel_response.status_code == 409 and created["id"] is not None:
                    finish_order(created["id"])
            except requests.RequestException:
                pass


@pytest.fixture
def order(order_factory):
    created = order_factory()
    if created["response"].status_code != 201 or created["id"] is None:
        pytest.fail(
            "Не удалось подготовить заказ: "
            f"{created['response'].status_code} {created['response'].text}"
        )
    return created

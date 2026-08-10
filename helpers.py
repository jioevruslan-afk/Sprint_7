import uuid

import allure
import requests

from urls import Urls


REQUEST_TIMEOUT = 60


@allure.step("Сгенерировать уникальные данные курьера")
def generate_courier_data():
    unique = uuid.uuid4().hex
    return {
        "login": f"courier-{unique}",
        "password": f"password-{unique}",
        "firstName": f"name-{unique[:10]}",
    }


@allure.step("Создать курьера")
def create_courier(payload):
    return requests.post(Urls.COURIER, json=payload, timeout=REQUEST_TIMEOUT)


@allure.step("Авторизовать курьера")
def login_courier(payload):
    credentials = {
        key: payload[key]
        for key in ("login", "password")
        if key in payload
    }
    return requests.post(Urls.COURIER_LOGIN, json=credentials, timeout=REQUEST_TIMEOUT)


@allure.step("Удалить курьера")
def delete_courier(courier_id=None):
    suffix = "" if courier_id is None else str(courier_id)
    return requests.delete(f"{Urls.COURIER}/{suffix}", timeout=REQUEST_TIMEOUT)


@allure.step("Создать заказ")
def create_order(payload):
    return requests.post(Urls.ORDERS, json=payload, timeout=REQUEST_TIMEOUT)


@allure.step("Получить список заказов")
def get_orders(params=None):
    return requests.get(Urls.ORDERS, params=params, timeout=REQUEST_TIMEOUT)


@allure.step("Отменить заказ")
def cancel_order(track):
    return requests.put(
        Urls.ORDER_CANCEL,
        params={"track": track},
        timeout=REQUEST_TIMEOUT,
    )


@allure.step("Принять заказ")
def accept_order(order_id=None, courier_id=None):
    suffix = "" if order_id is None else str(order_id)
    params = None if courier_id is None else {"courierId": courier_id}
    return requests.put(
        f"{Urls.ORDER_ACCEPT}/{suffix}",
        params=params,
        timeout=REQUEST_TIMEOUT,
    )


@allure.step("Получить заказ по номеру")
def get_order_by_track(track=None):
    params = None if track is None else {"t": track}
    return requests.get(Urls.ORDER_TRACK, params=params, timeout=REQUEST_TIMEOUT)


@allure.step("Завершить заказ")
def finish_order(order_id):
    return requests.put(
        f"{Urls.ORDER_FINISH}/{order_id}",
        timeout=REQUEST_TIMEOUT,
    )


def register_new_courier_and_return_login_password():
    payload = generate_courier_data()
    response = create_courier(payload)
    if response.status_code == 201:
        return [payload["login"], payload["password"], payload["firstName"]]
    return []

class Urls:
    BASE_URL = "https://qa-scooter.praktikum-services.ru/api/v1"

    COURIER = f"{BASE_URL}/courier"
    COURIER_LOGIN = f"{COURIER}/login"

    ORDERS = f"{BASE_URL}/orders"
    ORDER_ACCEPT = f"{ORDERS}/accept"
    ORDER_CANCEL = f"{ORDERS}/cancel"
    ORDER_FINISH = f"{ORDERS}/finish"
    ORDER_TRACK = f"{ORDERS}/track"

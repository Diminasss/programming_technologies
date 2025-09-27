class UserNotExistsException(Exception):
    def __init__(self):
        print("Пользователь не существует")


class OrderNotExistsException(Exception):
    def __init__(self):
        print("Заказ не существует")

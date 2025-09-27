class Phone:
    def __init__(self, model: str, battery_power: int, price: int) -> None:
        self.model: str = model
        self.battery_power: int = battery_power
        self.price: int = price

    def __eq__(self, other) -> bool:
        return self.price == other.price

    def __lt__(self, other) -> bool:
        return self.price < other.price

    def __gt__(self, other) -> bool:
        return self.price > other.price

    def __repr__(self) -> str:
        return f"Phone(model='{self.model}', battery_power={self.battery_power}, price={self.price})"

    def __str__(self) -> str:
        return f"Модель {self.model}, Мощность батареи {self.battery_power}, Цена {self.price}"


class NoPhonesInListException(Exception):
    pass


class ThisPhoneIsNotInListException(Exception):
    pass


class PhoneManager:
    def __init__(self, phones=None) -> None:
        if phones is None:
            phones = []
        self.phones = phones

    def add_phone(self, phone: Phone) -> None:
        self.phones.append(phone)

    def remove_phone(self, phone: Phone) -> None:
        if phone in self.phones:
            self.phones.remove(phone)
        else:
            raise ThisPhoneIsNotInListException

    def find_max_price_phone(self) -> int:
        if len(self.phones) > 0:
            return max(self.phones, key=lambda x: x.price)
        else:
            raise NoPhonesInListException

    def find_min_price_phone(self) -> int:
        if len(self.phones) > 0:
            return min(self.phones, key=lambda x: x.price)
        else:
            raise NoPhonesInListException

    def calculate_total_price(self) -> int:
        if len(self.phones) > 0:
            return sum(phone.price for phone in self.phones)
        raise NoPhonesInListException

    def sort_by_battery_power(self) -> None:
        if len(self.phones) > 0:
            self.phones.sort(key=lambda x: x.battery_power)
        else:
            raise NoPhonesInListException

    def display_phones(self) -> None:
        if len(self.phones) > 0:
            for phone in self.phones:
                print(phone)
        else:
            print("No phones found")


if __name__ == '__main__':
    # Пример использования
    phone1 = Phone("Xiaomi 14 256GB", 4610, 100000)
    phone2 = Phone("Samsung Galaxy S24 Ultra 256GB", 5000, 146999)
    phone3 = Phone("IPhone 15 Pro Max 256GB", 4441, 152099)

    phone_manager = PhoneManager([phone1, phone2, phone3])

    print("Телефоны до сортировки по мощности батареи:")
    phone_manager.display_phones()

    print("\nТелефоны после сортировки по мощности батареи:")
    phone_manager.sort_by_battery_power()
    phone_manager.display_phones()

    print("\nОбщая сумма:", phone_manager.calculate_total_price())

    print("\nТелефон с максимальной ценой:", phone_manager.find_max_price_phone())
    print("Телефон с минимальной ценой:", phone_manager.find_min_price_phone())

    print("Удаление")
    phone_manager.remove_phone(phone1)
    phone_manager.display_phones()
    print("Второе удаление")
    try:
        phone_manager.remove_phone(phone1)
    except ThisPhoneIsNotInListException:
        print("Невозможно удалить")

    print("Сортировка пустого списка")
    phone_manager.remove_phone(phone2)
    phone_manager.remove_phone(phone3)
    try:
        phone_manager.find_max_price_phone()
    except NoPhonesInListException:
        print("Нельзя произвести максимум")

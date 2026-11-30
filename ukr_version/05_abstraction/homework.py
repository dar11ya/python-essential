"""Завдання: Реалізація системи оплати для різних способів платежів"""

"""Створити абстрактний клас PaymentMethod, який буде визначати загальні методи для всіх
способів оплати.
Клас PaymentMethod повинен містити:
• Абстрактний метод process_payment(amount: float), який буде обробляти платіж на задану
суму.
• Абстрактний метод get_payment_details(), який повертатиме інформацію про платіжний
метод.
Створити підкласи для різних типів оплат:
• CreditCardPayment
• Додає атрибути card_number (номер картки) та card_holder (власник картки).
• Реалізує метод process_payment(), що імітує зняття коштів.
• Реалізує метод get_payment_details(), який повертає інформацію про картку
(заради безпеки лише останні 4 цифри).
• PayPalPayment
• Має атрибут email (адреса користувача PayPal).
• Реалізує метод process_payment(), що імітує проведення платежу через PayPal.
• Реалізує метод get_payment_details(), який повертає e-mail користувача.
• CryptoPayment
• Має атрибут wallet_address (адреса криптовалютного гаманця).
• Реалізує метод process_payment(), що імітує проведення транзакції в
криптовалюті.
• Реалізує метод get_payment_details(), який повертає гаманець користувача.
Створити об'єкти всіх трьох типів оплат, викликати для кожного методи process_payment() та
get_payment_details(), щоб продемонструвати роботу поліморфізму та абстракції."""

# from abc import ABC, abstractmethod
#
#
# class PaymentMethod(ABC):
#     def __init__(self, card_holder: str, balance: float):
#         self.card_holder = card_holder
#         self.balance = balance
#
#     @abstractmethod
#     def process_payment(self, amount: float):
#         pass
#
#     @abstractmethod
#     def get_payment_details(self):
#         pass
#
#
# class CreditCardPayment(PaymentMethod):
#     def __init__(self, card_holder: str, balance, card_number: str ):
#         super().__init__(card_holder, balance)
#         self.card_number = card_number
#         self.secure_card_number = card_number[-4:]
#
#     def process_payment(self, amount: float):
#         self.balance -= amount
#         return f"You withdrew {amount} from the card {self.secure_card_number} of {self.card_holder}"
#
#     def get_payment_details(self):
#         return f"The holder of card {self.secure_card_number} is {self.card_holder}. You have {self.balance} on your balance"
#
#
# class PayPalPayment(PaymentMethod):
#     def __init__(self, card_holder: str, balance: float, email: str):
#         super().__init__(card_holder, balance)
#         self.email = email
#
#     def process_payment(self, amount):
#         self.balance -= amount
#         return f"You took {amount} from {self.email}"
#
#     def get_payment_details(self):
#         return f"This account belongs to {self.card_holder}, {self.email}. You have {self.balance} on your balance"
#
#
# class CryptoPayment(PaymentMethod):
#     def __init__(self, wallet_address: str, card_holder: str, balance: float):
#         super().__init__(card_holder, balance)
#         self.wallet_address = wallet_address
#
#     def process_payment(self, amount):
#         self.balance -= amount
#         return f"You took {amount} from {self.wallet_address} account of {self.card_holder}"
#
#     def get_payment_details(self):
#         return f"Account {self.wallet_address} belongs to {self.card_holder}. You have {self.balance} on your balance"
#
# if __name__ == "__main__":
#     card = CreditCardPayment(card_number="123-456-7890", card_holder="Maks", balance=1000)
#     paypal = PayPalPayment(email="blablabla@gmail.com", card_holder="Oleksandr", balance=2000)
#     crypto_payment = CryptoPayment(wallet_address="A1S2D3F4G5G6H7", card_holder="Michelle", balance=1150)
#
#     print(card.get_payment_details())
#     print(paypal.get_payment_details())
#     print(crypto_payment.get_payment_details())
#
#     print(card.process_payment(100))
#     print(paypal.process_payment(100))
#     print(crypto_payment.process_payment(100))

"""Завдання 1: Реалізація системи замовлень у ресторані
    Створіть абстрактний клас Order, який має атрибут table_number та абстрактний метод
    calculate_total(). Створіть підкласи FoodOrder та DrinkOrder, які мають власний набір продуктів і
    реалізують метод для підрахунку загальної суми замовлення.
"""
# from abc import ABC, abstractmethod
# class Order(ABC):
#     def __init__(self, table_number: int):
#         self.table_number = table_number
#
#     @abstractmethod
#     def calculate_total(self):
#         pass
#
# class DrinkOrder(Order):
#     def __init__(self, table_number: int, drink_set: dict):
#         super().__init__(table_number)
#         self.drink_set = drink_set
#
#     def calculate_total(self):
#         total = 0
#         for drink, price in self.drink_set.items():
#             total += price
#         return f"The total amount on the {self.table_number} table number is {total}"
#
#
# class FoodOrder(Order):
#     def __init__(self, table_number: int, dishes_set: dict):
#         super().__init__(table_number)
#         self.dishes_set = dishes_set
#
#     def calculate_total(self):
#         total = 0
#         for dish, price in self.dishes_set.items():
#             total += price
#         return f"The total amount on the {self.table_number} table number is {total}"
#
# if __name__ == "__main__":
#     order1 = DrinkOrder(4, {"cola": 15, "water": 5})
#     print(order1.calculate_total())
#
#     order2 = FoodOrder(4, {"salmon": 45, "salad": 12})
#     print(order2.calculate_total())
#

"""Створіть інтерфейс StorageInterface, який містить методи save(data: str) та load(). Реалізуйте
підкласи LocalStorage (збереження у файл) та CloudStorage (імітація збереження в хмару) з
відповідною логікою.
"""

# from abc import ABC, abstractmethod
#
# class StorageInterface(ABC):
#     @abstractmethod
#     def save(self, data: str):
#         pass
#
#     @abstractmethod
#     def load(self, data: str):
#         pass
#
# class LocalStorage(StorageInterface):
#     def save(self, data: str):
#         return f"The file {data} is saved"
#
#     def load(self, data: str):
#         return f"The file {data} is loaded"
#
# class CloudStorage(StorageInterface):
#     def save(self, data: str):
#         return f"The file {data} is saved in the cloud"
#
#     def load(self, data: str):
#         return f"The file {data} is loaded in the cloud"
#
# if __name__ == "__main__":
#     saving1 = LocalStorage()
#     saving2 = CloudStorage()
#     print(saving1.save("file1"))
#     print(saving2.save("file5"))
#     print(saving1.load("file3"))
#     print(saving2.load("file13"))

"""
Завдання 3: Реалізація транспортної системи
Створіть абстрактний клас Transport, який має атрибути speed та capacity і метод move().
Реалізуйте підкласи Car, Bike та Bus, що перевизначають метод move(), демонструючи різні типи
транспорту.
"""

# from abc import ABC, abstractmethod
#
# class Transport(ABC):
#     def __init__(self, speed, capacity):
#         self.speed = speed
#         self.capacity = capacity
#
#     @abstractmethod
#     def move(self):
#         pass
#
# class Car(Transport):
#     def move(self):
#         return f"The car is driving on {self.speed} km/h with {self.capacity} passengers"
#
# class Bike(Transport):
#     def move(self):
#         return f"The bike is driving on {self.speed} km/h with {self.capacity} passengers"
#
# class Bus(Transport):
#     def move(self):
#         return f"The bus is driving on {self.speed} km/h with {self.capacity} passengers"
#
# if __name__ == '__main__':
#     car = Car(120, 2)
#     bike = Bike(50, 1)
#     bus = Bus(70, 34)
#     print(car.move())
#     print(bike.move())
#     print(bus.move())

"""Створіть інтерфейс Printable, який містить метод print_document(content: str). Реалізуйте класи
LaserPrinter та InkjetPrinter, які реалізують цей метод відповідно до свого типу принтера"""

from abc import ABC, abstractmethod

class Printable(ABC):
    @abstractmethod
    def print_document(self, content: str):
        pass

class LaserPrinter(Printable):
    def print_document(self, content: str):
        return f"This laser printer is printing {content}"

class InkjetPrinter(Printable):
    def print_document(self, content: str):
        return f"This inkjet printer is printing {content}"

if __name__ == "__main__":
    printing_by_laser_printer = LaserPrinter()
    print(printing_by_laser_printer.print_document("Cat"))

    printing_by_inkjet_printer = InkjetPrinter()
    print(printing_by_inkjet_printer.print_document("Poster"))

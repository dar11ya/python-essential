"""Task: Implementing a payment system for different payment methods"""

"""Create an abstract class PaymentMethod that defines the common methods for all
payment methods.
The PaymentMethod class must contain:
• An abstract method process_payment(amount: float) that processes a payment of the given
amount.
• An abstract method get_payment_details() that returns information about the payment
method.
Create subclasses for different payment types:
• CreditCardPayment
• Adds the attributes card_number (the card number) and card_holder (the card holder).
• Implements process_payment(), which simulates withdrawing funds.
• Implements get_payment_details(), which returns information about the card
(for security reasons, only the last 4 digits).
• PayPalPayment
• Has an attribute email (the PayPal user's address).
• Implements process_payment(), which simulates making a payment through PayPal.
• Implements get_payment_details(), which returns the user's e-mail.
• CryptoPayment
• Has an attribute wallet_address (the cryptocurrency wallet address).
• Implements process_payment(), which simulates a cryptocurrency transaction.
• Implements get_payment_details(), which returns the user's wallet.
Create objects of all three payment types and call process_payment() and
get_payment_details() on each of them to demonstrate polymorphism and abstraction."""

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

"""Task 1: Implementing a restaurant order system
    Create an abstract class Order with a table_number attribute and an abstract method
    calculate_total(). Create the subclasses FoodOrder and DrinkOrder, each with its own set of products
    and implementing a method that calculates the order total.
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

"""Create a StorageInterface interface that contains the methods save(data: str) and load(). Implement
the subclasses LocalStorage (saving to a file) and CloudStorage (simulated saving to the cloud) with
the appropriate logic.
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
Task 3: Implementing a transport system
Create an abstract class Transport with the attributes speed and capacity and a move() method.
Implement the subclasses Car, Bike and Bus that override the move() method, demonstrating different types
of transport.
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

"""Create a Printable interface that contains the method print_document(content: str). Implement the classes
LaserPrinter and InkjetPrinter, which implement this method according to their printer type"""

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

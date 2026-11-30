# Інтерфейси містять виключно абстрактні методи
# Не зберігають внутрішній стан
# Представляють контракт, що має бути реалізовано досірніми класами

"""На відміну від абстрактних класів:
    Призначення: Створення жорсткого переліку методів, що необхідно реалізувати в дочірніх класах
    Методи: Можуть включати тільки абстрактні методи
    Атрибути: Зазвичай не мають
    Ініціалізація: Не можуть ініціалізуватись напряму
    Множинне наслідування: Працює добре через відсутність реалізації
    Використання: Коли потрібно створити контракт для поведінки"""

from abc import ABC, abstractmethod

class Flyable(ABC):
    @abstractmethod
    def take_off(self):
        pass

    @abstractmethod
    def land(self):
        pass

class Drivable(ABC):
    @abstractmethod
    def drive(self):
        pass

    @abstractmethod
    def stop(self):
        pass


class Sailable(ABC):
    @abstractmethod
    def sail(self):
        pass

    @abstractmethod
    def anchor(self):
        pass

# Interfaces contain only abstract methods
# They don't store internal state
# They represent a contract that must be implemented by child classes

"""Unlike abstract classes:
    Purpose: Creating a strict list of methods that must be implemented in child classes
    Methods: Can include only abstract methods
    Attributes: Usually have none
    Initialization: Cannot be instantiated directly
    Multiple inheritance: Works well because there is no implementation
    Usage: When you need to create a contract for behavior"""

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

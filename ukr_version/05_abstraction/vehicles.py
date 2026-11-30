from abstraction import Vehicle
from interfaces import (
    Flyable,
    Drivable,
    Sailable
)

class Airplane(Vehicle, Flyable):
    def start_engine(self):
        return f"Airplane {self.model} engine started with turbine ingnition sequence."

    def take_off(self):
        return f"Airplane {self.model} is taking off."

    def land(self):
        return f"Airplane {self.model} is landing."

class Car(Vehicle, Drivable):
    def start_engine(self):
        return f"Car {self.model} engine started with a key or push-button."

    def drive(self):
        return f"Car {self.model} driving."

    def stop(self):
        return f"Car {self.model} has stopped."

class Yacht(Vehicle, Sailable):
    def start_engine(self):
        return f"Yacht {self.model} engine started with diesel motor."

    def sail(self):
        return f"Yacht {self.model} is sailing on the water."

    def anchor(self):
        return f"Yacht {self.model} has dropped an anchor."

if __name__ == "__main__":
    plane = Airplane("Boeing 747", 2020)
    car = Car("Form Mondeo", 2023)
    yacht = Yacht("Luxury Cruiser", 2019)

    print(plane.get_info())
    print(car.get_info())
    print(yacht.get_info())

    print(plane.start_engine())
    print(plane.take_off())
    print(plane.land())

    print(car.start_engine())
    print(car.drive())
    print(car.stop())

    print(yacht.start_engine())
    print(yacht.sail())
    print(yacht.anchor())

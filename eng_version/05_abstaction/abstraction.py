# ABSTRACTION
"""Lesson plan:
    - Introduction to abstraction
    - Abstract classes
    - Interfaces
    - Building abstractions
    - Comparing abstract classes and interfaces
"""

# Let's consider airplanes, cars and yachts. What they have in common is that they are mechanisms that let us move through space.
# Airplanes fly, cars travel on land, and yachts sail. When we look at these kinds of transport, we care about the function
# they perform, not how they are built. In other words, we perceive these objects as a whole, not as a collection of complex components.

"""
ABSTRACTION is one of the core principles of OOP that lets us hide the complex internal organization of certain parts of code, methods
or classes, exposing only the minimum details needed to interact with these entities. It allows developers to focus
on what an object does rather than how exactly it does it.

Advantages of abstraction:
    - Simplifying complex systems
    - Code reuse
    - Scalability
"""

"""Unlike interfaces:
    Purpose: Creating a base class with shared behavior
    Methods: Can include both abstract and regular methods
    Attributes: Can have attributes
    Initialization: Cannot be instantiated directly
    Multiple inheritance: Allowed, but can add complexity
    Usage: When shared behavior or attributes are needed"""

from abc import ABC, abstractmethod

class Vehicle(ABC):
    def __init__(self, model, year):
        self.model = model
        self.year = year

    @abstractmethod
    def start_engine(self):
        pass

    def get_info(self):
        return f"{self.model} {self.year}"

# v = Vehicle("model", "2020")  # Raises a TypeError: Vehicle has an abstract method (start_engine) that is not implemented, so it can't be instantiated

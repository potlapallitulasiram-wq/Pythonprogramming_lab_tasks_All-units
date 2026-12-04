
from abc import ABC, abstractmethod
import math


class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return round(math.pi * (self.radius ** 2), 2)

    def perimeter(self):
        return round(2 * math.pi * self.radius, 2)


rect = Rectangle(10, 5)
circ = Circle(7)

print(f"Rectangle -> Area: {rect.area()}, Perimeter: {rect.perimeter()}")
print(f"Circle    -> Area: {circ.area()}, Perimeter: {circ.perimeter()}")

# Abstract classes cannot be instantiated directly
try:
    s = Shape()
except TypeError as err:
    print("Cannot instantiate abstract class Shape:", err)

class Vehicle:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

    def start(self):
        return f"{self.brand} starts moving at {self.speed} km/h."


class Car(Vehicle):
    def __init__(self, brand, speed, fuel_type):
        super().__init__(brand, speed)
        self.fuel_type = fuel_type

    def car_info(self):
        return f"{self.brand} ({self.fuel_type}) — Top speed: {self.speed} km/h."


my_car = Car("Toyota", 180, "Hybrid")
print(my_car.start())
print(my_car.car_info())
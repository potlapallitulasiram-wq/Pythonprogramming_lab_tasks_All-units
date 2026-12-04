
class LivingBeing:
    def breathe(self):
        return "Breathing oxygen."


class Animal(LivingBeing):
    def eat(self):
        return "Eating food."


class Dog(Animal):
    def bark(self):
        return "Barking: Woof!"


# --- Multiple Inheritance: Flyer + Swimmer -> Duck ---
class Flyer:
    def move(self):
        return "Flying through the air."


class Swimmer:
    def swim(self):
        return "Swimming on water."


class Duck(Flyer, Swimmer):
    def quack(self):
        return "Quacking: Quack!"


dog = Dog()
print("Dog (Multilevel):", dog.breathe(), dog.eat(), dog.bark())

duck = Duck()
print("Duck (Multiple):", duck.move(), duck.swim(), duck.quack())
print("Duck MRO:", [cls.__name__ for cls in Duck.__mro__])
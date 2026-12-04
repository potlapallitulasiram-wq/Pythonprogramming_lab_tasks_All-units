
class Book:
    def __init__(self, title, author, price=299.0):
        # __init__ initializes object attributes when an instance is created
        self.title = title
        self.author = author
        self.price = price
        print(f"Initialized Book object: '{self.title}'")

    def show_details(self):
        return f"'{self.title}' by {self.author} — Price: Rs.{self.price:.2f}"


# Constructor runs automatically during object instantiation
b1 = Book("Python Crash Course", "Eric Matthes", 550.0)
b2 = Book("Clean Code", "Robert C. Martin")  # Uses default price=299.0

print(b1.show_details())
print(b2.show_details())
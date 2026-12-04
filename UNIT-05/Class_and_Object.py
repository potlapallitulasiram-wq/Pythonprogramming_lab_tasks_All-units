class Student:
    # Class attribute (shared across all instances)
    course = "B.Tech CSE (AI & ML)"

    def __init__(self, name, roll_no):
        # Instance attributes (unique to each object)
        self.name = name
        self.roll_no = roll_no

    # Instance method
    def display_info(self):
        return f"Name: {self.name} | Roll No: {self.roll_no} | Course: {self.course}"


# Creating an object (instance) of the Student class
student1 = Student("Aarav", "0283")

# Accessing attributes
print("Accessing instance attribute (name):", student1.name)
print("Accessing class attribute (course):", student1.course)

# Calling a method on the object
print("Calling method:", student1.display_info())
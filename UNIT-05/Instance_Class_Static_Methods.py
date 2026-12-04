
class Employee:
    company_name = "TechNova Solutions"
    raise_percentage = 1.05  # 5% default raise

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    # Instance method: operates on a specific object (uses self)
    def apply_raise(self):
        self.salary = round(self.salary * self.raise_percentage, 2)
        return f"{self.name}'s updated salary: Rs.{self.salary}"

    # Class method: operates on the class itself (uses cls)
    @classmethod
    def set_raise_percentage(cls, percent):
        cls.raise_percentage = 1 + (percent / 100)
        return f"Company raise set to {percent}% for {cls.company_name}"

    # Static method: utility logic independent of instance and class state
    @staticmethod
    def is_workday(day_name):
        return day_name.strip().capitalize() not in ("Saturday", "Sunday")


emp = Employee("Ananya", 50000)
print(emp.apply_raise())

print(Employee.set_raise_percentage(10))
print(emp.apply_raise())

print("Is Monday a workday?", Employee.is_workday("Monday"))
print("Is Sunday a workday?", Employee.is_workday("Sunday"))
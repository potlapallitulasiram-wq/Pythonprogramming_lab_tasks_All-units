

class Account:
    def __init__(self, owner, balance, pin):
        self.owner = owner          # Public attribute
        self._account_type = "Savings"  # Protected attribute (single underscore convention)
        self.__balance = balance    # Private attribute (name-mangled to _Account__balance)
        self.__pin = pin            # Private attribute

    def show_summary(self):
        return f"Owner: {self.owner}, Type: {self._account_type}, Balance: Rs.{self.__balance}"


acc = Account("Karthik", 15000, 4321)

print("Public owner:", acc.owner)
print("Protected type (accessible by convention):", acc._account_type)
print(acc.show_summary())

try:
    print(acc.__balance)
except AttributeError as err:
    print("Direct access to __balance failed:", err)

# Name-mangled access exists internally in Python, though discouraged
print("Name-mangled balance (_Account__balance):", acc._Account__balance)
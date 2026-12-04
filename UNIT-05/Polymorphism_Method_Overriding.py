
class Payment:
    def pay(self, amount):
        raise NotImplementedError("Subclasses must override pay().")


class CreditCardPayment(Payment):
    def pay(self, amount):
        return f"Paid Rs.{amount:.2f} using Credit Card (2% reward points added)."


class UPIPayment(Payment):
    def pay(self, amount):
        return f"Paid Rs.{amount:.2f} via instant UPI transfer."


class CashPayment(Payment):
    def pay(self, amount):
        return f"Paid Rs.{amount:.2f} in cash at counter."


def checkout(payment_method, total_amount):
    # Same interface works polymorphically across distinct payment classes
    print(payment_method.pay(total_amount))


transactions = [
    (CreditCardPayment(), 2400),
    (UPIPayment(), 850),
    (CashPayment(), 300),
]

for method, amt in transactions:
    checkout(method, amt)

from abc import ABC, abstractmethod


class BankAccount(ABC):
    bank_name = "Horizon National Bank"

    def __init__(self, account_number, holder_name, balance=0.0):
        self.account_number = account_number
        self.holder_name = holder_name
        self._balance = float(balance)  # Protected balance

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self._balance += amount
        print(f"Deposited Rs.{amount:.2f} into {self.account_number}. New balance: Rs.{self._balance:.2f}")

    @abstractmethod
    def withdraw(self, amount):
        pass

    def __str__(self):
        return f"[{self.account_number}] {self.holder_name} | Balance: Rs.{self._balance:.2f}"


class SavingsAccount(BankAccount):
    def __init__(self, account_number, holder_name, balance=0.0, min_balance=1000.0):
        super().__init__(account_number, holder_name, balance)
        self.min_balance = min_balance

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif self._balance - amount < self.min_balance:
            print(
                f"Cannot withdraw Rs.{amount:.2f}: must maintain minimum balance of Rs.{self.min_balance:.2f}."
            )
        else:
            self._balance -= amount
            print(f"Withdrew Rs.{amount:.2f} from Savings {self.account_number}. Balance: Rs.{self._balance:.2f}")


class CurrentAccount(BankAccount):
    def __init__(self, account_number, holder_name, balance=0.0, overdraft_limit=5000.0):
        super().__init__(account_number, holder_name, balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif self._balance - amount < -self.overdraft_limit:
            print(f"Withdrawal of Rs.{amount:.2f} exceeds overdraft limit of Rs.{self.overdraft_limit:.2f}.")
        else:
            self._balance -= amount
            print(f"Withdrew Rs.{amount:.2f} from Current {self.account_number}. Balance: Rs.{self._balance:.2f}")


def main():
    sav = SavingsAccount("SAV101", "Rohan", balance=5000)
    cur = CurrentAccount("CUR202", "Priya", balance=2000)

    sav.deposit(1500)
    sav.withdraw(5800)  # Blocked by Rs.1000 minimum balance rule
    sav.withdraw(2000)

    cur.withdraw(6500)  # Uses overdraft facility up to -Rs.5000
    cur.deposit(5000)

    print("\n--- Final Account Summary ---")
    for acct in (sav, cur):
        print(acct)


if __name__ == "__main__":
    main()
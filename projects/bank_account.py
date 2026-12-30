"""Demonstrate encapsulation with a bank account."""

import math


class BankAccount:
    def __init__(self, owner: str, opening_balance: float = 0.0) -> None:
        if not owner.strip():
            raise ValueError("Owner name cannot be empty.")
        if not math.isfinite(opening_balance) or opening_balance < 0:
            raise ValueError("Opening balance must be a non-negative number.")

        self.__owner = owner.strip()
        self.__balance = opening_balance

    @property
    def owner(self) -> str:
        return self.__owner

    @property
    def balance(self) -> float:
        return self.__balance

    def deposit(self, amount: float) -> None:
        if not math.isfinite(amount) or amount <= 0:
            raise ValueError("Deposit amount must be greater than zero.")
        self.__balance += amount

    def withdraw(self, amount: float) -> None:
        if not math.isfinite(amount) or amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")
        if amount > self.__balance:
            raise ValueError("Insufficient funds.")
        self.__balance -= amount


def main() -> None:
    account = BankAccount("Alex", 100.0)
    account.deposit(50.0)
    account.withdraw(20.0)
    print(f"{account.owner}'s balance: ${account.balance:.2f}")


if __name__ == "__main__":
    main()

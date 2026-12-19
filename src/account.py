from src.exceptions import (
    InsufficientBalanceError,
    InvalidAmountError
)


class Account:
    def __init__(self, account_number, holder_name, balance=0):
        self.account_number = account_number
        self.holder_name = holder_name
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise InvalidAmountError("Amount must be positive.")

        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise InvalidAmountError("Amount must be positive.")

        if amount > self.__balance:
            raise InsufficientBalanceError("Insufficient balance.")

        self.__balance -= amount

    def get_balance(self):
        return self.__balance

    def account_type(self):
        return "General Account"


class SavingsAccount(Account):
    def account_type(self):
        return "Savings Account"


class CurrentAccount(Account):
    def account_type(self):
        return "Current Account"
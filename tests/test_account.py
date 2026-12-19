import unittest

from src.account import Account, SavingsAccount, CurrentAccount
from src.exceptions import (
    InsufficientBalanceError,
    InvalidAmountError
)


class TestAccount(unittest.TestCase):

    def setUp(self):
        self.account = SavingsAccount("101", "Rahul", 1000)

    def test_deposit(self):
        self.account.deposit(500)
        self.assertEqual(self.account.get_balance(), 1500)

    def test_withdraw(self):
        self.account.withdraw(200)
        self.assertEqual(self.account.get_balance(), 800)

    def test_insufficient_balance(self):
        with self.assertRaises(InsufficientBalanceError):
            self.account.withdraw(2000)

    def test_invalid_amount(self):
        with self.assertRaises(InvalidAmountError):
            self.account.deposit(-100)

    def test_account_type(self):
        self.assertEqual(self.account.account_type(), "Savings Account")

    def test_current_account(self):
        account = CurrentAccount("102", "Amit", 500)
        self.assertEqual(account.account_type(), "Current Account")

    def test_base_account(self):
        account = Account("103", "Neha", 300)
        self.assertEqual(account.account_type(), "General Account")


if __name__ == "__main__":
    unittest.main()
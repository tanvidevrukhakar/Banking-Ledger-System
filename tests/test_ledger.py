import unittest
from unittest.mock import Mock, patch

from src.ledger import BankingLedger
from src.exceptions import AccountNotFoundError


class TestBankingLedger(unittest.TestCase):

    def setUp(self):
        self.patcher = patch("src.ledger.Storage")
        self.mock_storage = self.patcher.start()
        self.mock_storage.return_value.load_accounts.return_value = {}

        self.ledger = BankingLedger()

    def tearDown(self):
        self.patcher.stop()

    def test_create_account(self):
        account = self.ledger.create_account("101", "Rahul")
        self.assertEqual(account.holder_name, "Rahul")

    def test_get_account(self):
        self.ledger.create_account("101", "Rahul")
        account = self.ledger.get_account("101")
        self.assertEqual(account.account_number, "101")

    def test_account_not_found(self):
        with self.assertRaises(AccountNotFoundError):
            self.ledger.get_account("999")

    def test_deposit(self):
        self.ledger.create_account("101", "Rahul")
        self.ledger.deposit("101", 500)

        account = self.ledger.get_account("101")
        self.assertEqual(account.get_balance(), 500)

    def test_withdraw(self):
        self.ledger.create_account("101", "Rahul")
        self.ledger.deposit("101", 1000)
        self.ledger.withdraw("101", 300)

        account = self.ledger.get_account("101")
        self.assertEqual(account.get_balance(), 700)

    def test_save_accounts(self):
        self.ledger.create_account("101", "Rahul")
        self.mock_storage.return_value.save_accounts.assert_called()


if __name__ == "__main__":
    unittest.main()
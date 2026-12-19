import unittest
import tempfile
import os

from src.storage import Storage


class TestStorage(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.storage = Storage(self.temp_dir.name)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_save_accounts(self):
        accounts = {
            "101": {
                "holder_name": "Rahul",
                "balance": 1000,
                "account_type": "Savings Account"
            }
        }

        self.storage.save_accounts(accounts)

        loaded = self.storage.load_accounts()
        self.assertEqual(loaded, accounts)

    def test_load_empty_accounts(self):
        loaded = self.storage.load_accounts()
        self.assertEqual(loaded, {})

    def test_save_transaction(self):
        transaction = {
            "account_number": "101",
            "transaction_type": "deposit",
            "amount": 500
        }

        self.storage.save_transaction(transaction)

        self.assertTrue(
            os.path.exists(self.storage.transactions_file)
        )

    def test_multiple_transactions(self):
        transaction = {
            "account_number": "101",
            "transaction_type": "deposit",
            "amount": 500
        }

        self.storage.save_transaction(transaction)
        self.storage.save_transaction(transaction)

        with open(self.storage.transactions_file, "r") as file:
            lines = file.readlines()

        self.assertEqual(len(lines), 3)


if __name__ == "__main__":
    unittest.main()
import json
import csv
import os


class Storage:
    def __init__(self, data_folder="data"):
        self.data_folder = data_folder
        os.makedirs(data_folder, exist_ok=True)

        self.accounts_file = os.path.join(
            data_folder, "accounts.json"
        )
        self.transactions_file = os.path.join(
            data_folder, "transactions.csv"
        )

    def save_accounts(self, accounts):
        with open(self.accounts_file, "w") as file:
            json.dump(accounts, file, indent=4)

    def load_accounts(self):
        if not os.path.exists(self.accounts_file):
            return {}

        with open(self.accounts_file, "r") as file:
            return json.load(file)

    def save_transaction(self, transaction):
        file_exists = os.path.exists(self.transactions_file)

        with open(self.transactions_file, "a", newline="") as file:
            writer = csv.writer(file)

            if not file_exists:
                writer.writerow([
                    "account_number",
                    "transaction_type",
                    "amount"
                ])

            writer.writerow([
                transaction["account_number"],
                transaction["transaction_type"],
                transaction["amount"]
            ])
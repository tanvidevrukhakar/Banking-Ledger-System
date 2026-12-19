from src.account import Account, SavingsAccount, CurrentAccount
from src.exceptions import AccountNotFoundError
from src.storage import Storage


class BankingLedger:
    def __init__(self):
        self.storage = Storage()
        self.accounts = {}
        self.load_accounts()

    def create_account(self, account_number, holder_name, account_type="savings"):
        if account_type == "savings":
            account = SavingsAccount(account_number, holder_name)
        elif account_type == "current":
            account = CurrentAccount(account_number, holder_name)
        else:
            account = Account(account_number, holder_name)

        self.accounts[account_number] = account
        self.save_accounts()
        return account

    def get_account(self, account_number):
        if account_number not in self.accounts:
            raise AccountNotFoundError("Account not found.")

        return self.accounts[account_number]

    def deposit(self, account_number, amount):
        account = self.get_account(account_number)
        account.deposit(amount)

        self.storage.save_transaction({
            "account_number": account_number,
            "transaction_type": "deposit",
            "amount": amount
        })

        self.save_accounts()

    def withdraw(self, account_number, amount):
        account = self.get_account(account_number)
        account.withdraw(amount)

        self.storage.save_transaction({
            "account_number": account_number,
            "transaction_type": "withdraw",
            "amount": amount
        })

        self.save_accounts()

    def save_accounts(self):
        account_data = {}

        for number, account in self.accounts.items():
            account_data[number] = {
                "holder_name": account.holder_name,
                "balance": account.get_balance(),
                "account_type": account.account_type()
            }

        self.storage.save_accounts(account_data)

    def load_accounts(self):
        account_data = self.storage.load_accounts()

        for number, details in account_data.items():
            account_type = details["account_type"]

            if account_type == "Savings Account":
                account = SavingsAccount(number, details["holder_name"],
                                         details["balance"])
            elif account_type == "Current Account":
                account = CurrentAccount(number, details["holder_name"],
                                         details["balance"])
            else:
                account = Account(number, details["holder_name"],
                                  details["balance"])

            self.accounts[number] = account
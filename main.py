from src.ledger import BankingLedger
from src.exceptions import BankingError


def main():
    ledger = BankingLedger()

    while True:
        print("\n===== BANKING LEDGER SYSTEM =====")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Check Balance")
        print("5. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                number = input("Enter account number: ")
                name = input("Enter account holder name: ")
                account_type = input("Enter savings or current: ").lower()

                ledger.create_account(number, name, account_type)
                print("Account created successfully!")

            elif choice == "2":
                number = input("Enter account number: ")
                amount = float(input("Enter deposit amount: "))

                ledger.deposit(number, amount)
                print("Money deposited successfully!")

            elif choice == "3":
                number = input("Enter account number: ")
                amount = float(input("Enter withdrawal amount: "))

                ledger.withdraw(number, amount)
                print("Money withdrawn successfully!")

            elif choice == "4":
                number = input("Enter account number: ")
                account = ledger.get_account(number)

                print("Balance:", account.get_balance())

            elif choice == "5":
                print("Thank you for using Banking Ledger System!")
                break

            else:
                print("Invalid choice. Try again.")

        except BankingError as error:
            print("Error:", error)

        except ValueError:
            print("Please enter a valid number.")


if __name__ == "__main__":
    main()
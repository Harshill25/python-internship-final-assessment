import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("bank_data.json")


class BankAccount:
    def __init__(self, name, account_number):
        self.name = name
        self.account_number = account_number
        self.balance = 0
        self.transactions = []

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.transactions.append(f"Deposited: Rs. {amount}")
            print("Money deposited successfully!")
            return True
        else:
            print("Amount must be positive.")
            return False

    def withdraw(self, amount):
        if amount <= 0:
            print("Amount must be positive.")
        elif amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount
            self.transactions.append(f"Withdrawn: Rs. {amount}")
            print("Money withdrawn successfully!")
            return True
        return False

    def check_balance(self):
        print("Current Balance: Rs.", self.balance)

    def display_details(self):
        print("\n--- Account Details ---")
        print("Name:", self.name)
        print("Account Number:", self.account_number)
        print("Balance: Rs.", self.balance)

    def transaction_history(self):
        print("\n--- Transaction History ---")
        if not self.transactions:
            print("No transactions yet.")
        else:
            for transaction in self.transactions:
                print(transaction)

    def to_dict(self):
        return {
            "name": self.name,
            "account_number": self.account_number,
            "balance": self.balance,
            "transactions": self.transactions
        }


def save_data(account):
    with open(DATA_FILE, "w") as file:
        json.dump(account.to_dict(), file, indent=4)


def load_data():
    if DATA_FILE.exists():
        try:
            with open(DATA_FILE, "r") as file:
                data = json.load(file)

            account = BankAccount(
                data["name"],
                data["account_number"]
            )
            account.balance = data["balance"]
            account.transactions = data["transactions"]
            return account

        except (json.JSONDecodeError, KeyError, TypeError):
            print("Saved data is invalid. Starting a new account.")
    return None


account = load_data()

if account:
    print("Previous account loaded successfully!")

while True:
    print("\n===== BANK MANAGEMENT SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Transaction History")
    print("6. Account Details")
    print("7. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            if account:
                print("An account already exists!")
            else:
                name = input("Enter your name: ")
                account_number = input("Enter account number: ")

                account = BankAccount(name, account_number)
                save_data(account)
                print("Account created successfully!")

        elif choice == 2:
            if account:
                amount = float(input("Enter deposit amount: "))
                if account.deposit(amount):
                    save_data(account)
            else:
                print("Please create an account first.")

        elif choice == 3:
            if account:
                amount = float(input("Enter withdrawal amount: "))
                if account.withdraw(amount):
                    save_data(account)
            else:
                print("Please create an account first.")

        elif choice == 4:
            if account:
                account.check_balance()
            else:
                print("Please create an account first.")

        elif choice == 5:
            if account:
                account.transaction_history()
            else:
                print("Please create an account first.")

        elif choice == 6:
            if account:
                account.display_details()
            else:
                print("Please create an account first.")

        elif choice == 7:
            print("Thank you for using Bank Management System!")
            break

        else:
            print("Invalid choice! Please try again.")

    except ValueError:
        print("Please enter a valid number.")
"""Represent one bank account in the banking system."""


class BankAccount:
    """Store the information and actions for one bank account."""

    def __init__(self, account_number, owner, balance, account_type):
        """Create a bank account with an owner and starting balance."""
        self.account_number = account_number
        self.owner = owner
        self.balance = balance
        self.account_type = account_type.upper()

        self.owner.add_account(self)

    def check_balance(self):
        """Show the current balance of the account."""
        print(f"Account's Balance ({self.account_number}): {self.balance}")

    def deposit(self, amount):
        """Add money to the account if the amount is valid."""
        if amount <= 0:
            print("Please input a valid amount")
            return False

        self.balance += amount
        print("Deposited:", amount)
        self.check_balance()
        return True

    def withdraw(self, amount):
        """Take money from the account if there are enough funds."""
        if amount <= 0:
            print("Please input a valid amount")
            return False

        if self.balance - amount < 0:
            print("Insufficient Funds")
            return False

        self.balance -= amount
        print("Withdrawn:", amount)
        self.check_balance()
        return True

    def show_info(self):
        """Show the main information about the account."""
        print("Account Number:", self.account_number)
        print("Owner:", self.owner.name)
        print("Balance:", self.balance)
        print("Type:", self.account_type)

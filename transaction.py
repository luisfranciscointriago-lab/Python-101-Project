"""Represent a deposit or withdrawal made on an account."""

from datetime import datetime


class Transaction:
    """Store the details of one bank transaction."""

    def __init__(self, account_number, amount, transaction_type):
        """Create a transaction with the current date and time."""
        self.account_number = account_number
        self.amount = amount
        self.transaction_type = transaction_type.upper()
        self.date = datetime.now()

    def show_info(self):
        """Show all information about the transaction."""
        print("Account Number:", self.account_number)
        print("Type:", self.transaction_type)
        print("Amount:", self.amount)
        print("Date:", self.date)

    def is_deposit(self):
        """Return True if the transaction is a deposit."""
        return self.transaction_type == 'DEPOSIT'

    def is_withdraw(self):
        """Return True if the transaction is a withdrawal."""
        return self.transaction_type == 'WITHDRAW'

    def show_summary(self):
        """Show a short summary of the transaction."""
        print(
            f"{self.transaction_type} of {self.amount} "
            f"on account {self.account_number}"
        )

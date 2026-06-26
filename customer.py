"""Represent one customer in the banking system."""


class Customer:
    """Store the customer's information and accounts."""

    def __init__(self, customer_id, name, email):
        """Create a customer with an id, name, and email."""
        self.customer_id = customer_id
        self.name = name
        self.email = email
        self.accounts = []

    def show_info(self):
        """Show the main information about the customer."""
        print("Customer ID:", self.customer_id)
        print("Name:", self.name)
        print("Email:", self.email)
        print("Number of accounts:", len(self.accounts))

    def add_account(self, account):
        """Add a bank account to this customer."""
        self.accounts.append(account)

    def show_accounts_info(self):
        """Show all accounts that belong to this customer."""
        if len(self.accounts) == 0:
            print("This customer has no accounts.")
            return

        for account in self.accounts:
            account.show_info()
            print("")

    def get_total_balance(self):
        """Return the total balance from all customer accounts."""
        total = 0

        for account in self.accounts:
            total += account.balance

        return total

"""Store the bank customers, accounts, and transactions."""

import csv

from classes.bank_account import BankAccount
from classes.customer import Customer
from classes.transaction import Transaction


class Bank:
    """Represent the bank and keep its main records."""

    def __init__(self):
        """Create empty lists for customers, accounts, and transactions."""
        self.customers = []
        self.accounts = []
        self.transactions = []

    def add_customer(self, customer_id, name, email):
        """Add a new customer to the bank."""
        new_customer = Customer(customer_id, name, email)

        self.customers.append(new_customer)
        return new_customer

    def get_customers(self):
        """Return a simple list with the customer ids and names."""
        customers = []

        for customer in self.customers:
            customers.append(f"{customer.customer_id}:{customer.name}")

        return customers

    def add_account(self, account_number, owner, balance, account_type):
        """Add a new bank account for a customer."""
        new_account = BankAccount(account_number, owner, balance, account_type)

        self.accounts.append(new_account)
        return new_account

    def deposit(self, account, amount):
        """Deposit money and save the transaction if it works."""
        if account.deposit(amount):
            new_transaction = Transaction(account.account_number, amount, "Deposit")
            self.transactions.append(new_transaction)

    def withdraw(self, account, amount):
        """Withdraw money and save the transaction if it works."""
        if account.withdraw(amount):
            new_transaction = Transaction(account.account_number, amount, "Withdraw")
            self.transactions.append(new_transaction)

    def get_accounts(self):
        """Return a list with all account numbers."""
        accounts = []

        for account in self.accounts:
            accounts.append(account.account_number)

        return accounts

    def add_transaction(self, transaction):
        """Add an existing transaction to the bank."""
        self.transactions.append(transaction)

    def find_customer(self, customer_id):
        """Find a customer by id and return it."""
        for customer in self.customers:
            if customer.customer_id == customer_id:
                return customer

        return None

    def find_account(self, account_number):
        """Find an account by account number and return it."""
        for account in self.accounts:
            if account.account_number == account_number:
                return account

        return None

    def export_transactions(self):
        """Export all transactions to a CSV file."""
        with open("transactions.csv", "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Account Number", "Type", "Amount", "Date"])

            # Each transaction is written as one row in the CSV file.
            for transaction in self.transactions:
                writer.writerow([
                    transaction.account_number,
                    transaction.transaction_type,
                    transaction.amount,
                    transaction.date,
                ])

        print("Transactions exported successfully.")

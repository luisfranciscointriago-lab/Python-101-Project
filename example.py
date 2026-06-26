"""Show a simple example of how the banking classes can be used."""

from classes.bank import Bank


bank = Bank()

customer = bank.add_customer("1", "Ana", "ana@example.com")
account = bank.add_account("001", customer, 100.0, "Savings")

bank.deposit(account, 50.0)
bank.withdraw(account, 25.0)

print("")
print("Customer information:")
customer.show_info()

print("")
print("Account information:")
account.show_info()

print("")
print("Transactions:")
for transaction in bank.transactions:
    transaction.show_summary()

bank.export_transactions()

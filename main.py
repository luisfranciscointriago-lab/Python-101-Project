"""Run the menu for a simple banking system."""

from classes.bank import Bank


def menu():
    """Show the options that the user can choose from."""
    print("")
    print("1. Create customer")
    print("2. Create account")
    print("3. Deposit money")
    print("4. Withdraw money")
    print("5. Show customer accounts")
    print("6. Show transactions")
    print("7. Export transactions")
    print("8. Exit")
    print("")


def create_customer(bank):
    """Ask for customer details and add the customer to the bank."""
    customer_id = input("Enter id: ")
    name = input("Enter name: ")
    email = input("Enter email: ")

    bank.add_customer(customer_id, name, email)


def create_account(bank):
    """Ask for account details and create an account for a customer."""
    print(bank.get_customers())
    customer_id = input("Enter the customer's id: ")
    customer = bank.find_customer(customer_id)

    if customer is None:
        print("Invalid customer id.")
        return

    number = input("Enter account number: ")
    balance = convert_to_float(input("Enter balance: "))

    if balance is None:
        print("Invalid Amount")
        return

    account_type = input("Enter type (Savings/Checking): ")

    bank.add_account(number, customer, balance, account_type)


def deposit_money(bank):
    """Ask for an account and deposit money into it."""
    print(bank.get_accounts())
    account_number = input("Enter the account's number: ")
    account = bank.find_account(account_number)

    if account is None:
        print("Invalid account number.")
        return

    deposit_amount = convert_to_float(input("Enter deposit amount: "))

    if deposit_amount is None:
        print("Invalid deposit amount.")
        return

    bank.deposit(account, deposit_amount)


def withdraw_money(bank):
    """Ask for an account and withdraw money from it."""
    print(bank.get_accounts())
    account_number = input("Enter the account's number: ")
    account = bank.find_account(account_number)

    if account is None:
        print("Invalid account number.")
        return

    withdraw_amount = convert_to_float(input("Enter withdrawal amount: "))

    if withdraw_amount is None:
        print("Invalid Withdraw amount.")
        return

    bank.withdraw(account, withdraw_amount)


def show_customer_accounts(bank):
    """Show all customers and their bank accounts."""
    for customer in bank.customers:
        print("-------------")
        customer.show_info()
        for account in customer.accounts:
            account.show_info()
            print("-------------")

        print("-------------")


def show_transactions(bank):
    """Show a short list of all transactions."""
    for transaction in bank.transactions:
        transaction.show_summary()


def convert_to_float(value):
    """Convert text to a float number and return None if it is invalid."""
    try:
        number = float(value)
        return number
    except ValueError:
        return None


if __name__ == "__main__":
    bank = Bank()

    option = ""

    # This loop keeps the program running until the user chooses to exit.
    while True:
        menu()
        option = input("Select an option: ")
        if option == "1":
            create_customer(bank)
        elif option == "2":
            create_account(bank)
        elif option == "3":
            deposit_money(bank)
        elif option == "4":
            withdraw_money(bank)
        elif option == "5":
            show_customer_accounts(bank)
        elif option == "6":
            show_transactions(bank)
        elif option == "7":
            bank.export_transactions()
        elif option == "8":
            break
        else:
            print("Enter a valid option.")

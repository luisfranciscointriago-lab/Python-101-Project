# Python-101-Project
# Simple Banking System

## Overview

This project is a small banking system made in Python. It lets a user create
customers, create bank accounts, deposit money, withdraw money, view
transactions, and export transactions to a CSV file.

## How to Run the Program

1. Make sure Python is installed on your computer.
2. Open a terminal in the project folder.
3. Run this command:

```bash
python main.py
```

## Example Usage

When the program starts, it shows a menu:

```text
1. Create customer
2. Create account
3. Deposit money
4. Withdraw money
5. Show customer accounts
6. Show transactions
7. Export transactions
8. Exit
```

Example steps:

1. Create a customer.
2. Create an account for that customer.
3. Deposit money into the account.
4. Withdraw money from the account.
5. Show the transaction list.
6. Export the transactions to `transactions.csv`.

## Key Features

- Create bank customers.
- Create bank accounts for customers.
- Deposit and withdraw money.
- Save deposit and withdrawal records as transactions.
- Show customers, accounts, and transactions.
- Export transactions to a CSV file.
- Handle invalid number input without crashing.

## Main Files

- `main.py`: Runs the menu and handles user input.
- `example.py`: Shows a simple example of how the classes can be used.
- `classes/bank.py`: Stores customers, accounts, and transactions.
- `classes/bank_account.py`: Contains the bank account class.
- `classes/customer.py`: Contains the customer class.
- `classes/transaction.py`: Contains the transaction class.
- `transactions.csv`: Created when transactions are exported.

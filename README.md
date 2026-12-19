Banking Ledger System

Project Description

The Banking Ledger System is a Python-based application that manages basic banking operations using Object-Oriented Programming.

Features

- Create bank accounts.
- Deposit money.
- Withdraw money.
- Check account balance.
- Handle banking errors using custom exceptions.
- Store account information using JSON.
- Store transaction history using CSV.
- Load previously saved accounts.

Technologies Used

- Python
- JSON
- CSV
- Pytest
- Pytest Coverage

Project Structure

Banking Ledger System/
│
├── src/
│   ├── __init__.py
│   ├── account.py
│   ├── exceptions.py
│   ├── ledger.py
│   └── storage.py
│
├── tests/
│   ├── __init__.py
│   ├── test_account.py
│   ├── test_ledger.py
│   └── test_storage.py
│
├── data/
├── main.py
├── pyproject.toml
└── README.md

Installation

Install the required testing packages:

python -m pip install pytest pytest-cov

Run the Application

python main.py

Run Unit Tests

python -m pytest

Check Test Coverage

python -m pytest --cov=src --cov-report=term-missing

OOP Concepts Used

- Inheritance
- Encapsulation
- Polymorphism

Data Storage

- JSON is used for account information.
- CSV is used for transaction history.

Author

Python Internship Project
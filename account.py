import datetime
import json
import os

class Account:
    def __init__(self, account_holder):
        self.account_holder = account_holder
        self.balance = 0.0
        self.transactions = []

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than zero.")

        self.balance += amount
        self._record_transaction("DEPOSIT", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")

        if amount > self.balance:
            raise ValueError("Insufficient funds.")

        self.balance -= amount
        self._record_transaction("WITHDRAWAL", amount)

    def get_balance(self):
        return self.balance

    def get_transactions(self):
        return self.transactions

    def _record_transaction(self, transaction_type, amount):
        transaction = {
            "type": transaction_type,
            "amount": amount,
            "timestamp": datetime.datetime.now().isoformat()
        }
        self.transactions.append(transaction)

    def save_to_file(self):
        data = {
            "account_holder": self.account_holder,
            "balance": self.balance,
            "transactions": self.transactions
        }

        with open("data/accounts.json", "w") as f:
            json.dump(data, f, indent=4)

    @classmethod
    def load_from_file(cls):
        if not os.path.exists("data/accounts.json"):
            return None

        with open("data/accounts.json", "r") as f:
            try:
                data = json.load(f)
            except json.JSONDecodeError:
                return None
        account = cls(data["account_holder"])
        account.balance = data["balance"]
        account.transactions = data["transactions"]
        return account
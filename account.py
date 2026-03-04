import datetime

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
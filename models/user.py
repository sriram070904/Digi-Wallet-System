class User:
    def __init__(self, name):
        self.name = name
        self.balance = 0
        self.transactions = []

    def update_balance(self, amount):
        self.balance += amount

    def add_transaction(self, txn_str):
        self.transactions.append(txn_str)

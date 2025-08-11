from models.transaction import Transaction

class WalletService:
    def __init__(self, user, store):
        self.user = user
        self.store = store

    def add_money(self, amount):
        self.user.balance += amount
        self.store.update_balance(self.user.name, self.user.balance)
        txn = Transaction("Wallet", self.user.name, amount, "add")
        self.store.insert_transaction(txn.from_user, txn.to_user, txn.amount, txn.txn_type)

    def spend_money(self, amount):
        if self.user.balance < amount:
            raise ValueError("Insufficient balance")
        self.user.balance -= amount
        self.store.update_balance(self.user.name, self.user.balance)
        txn = Transaction(self.user.name, "Wallet", amount, "spend")
        self.store.insert_transaction(txn.from_user, txn.to_user, txn.amount, txn.txn_type)

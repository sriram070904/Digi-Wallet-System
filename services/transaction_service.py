from models.transaction import Transaction

class TransactionService:
    def __init__(self, store):
        self.store = store

    def transfer(self, sender, receiver, amount):
        if sender.balance < amount:
            raise ValueError("Insufficient balance")
        sender.balance -= amount
        receiver.balance += amount
        self.store.update_balance(sender.name, sender.balance)
        self.store.update_balance(receiver.name, receiver.balance)
        txn = Transaction(sender.name, receiver.name, amount, "transfer")
        self.store.insert_transaction(txn.from_user, txn.to_user, txn.amount, txn.txn_type)

class Transaction:
    def __init__(self, from_user, to_user, amount, txn_type):
        self.from_user = from_user
        self.to_user = to_user
        self.amount = amount
        self.txn_type = txn_type

    def __str__(self):
        return f"{self.txn_type} | From: {self.from_user} To: {self.to_user} ₹{self.amount}"

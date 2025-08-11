class UserService:
    def __init__(self, store):
        self.store = store

    def create_wallet(self, name):
        if not self.store.user_exists(name):
            self.store.create_user(name)
            return True
        return False

    def get_user(self, name):
        data = self.store.get_user(name)
        if data:
            class User:
                def __init__(self, name, balance):
                    self.name = name
                    self.balance = balance
                    self.transactions = []
            return User(data[0], data[1])
        return None

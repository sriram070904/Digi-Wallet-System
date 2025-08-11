from storage.sqlite_store import SQLiteStore
from services.user_service import UserService
from services.wallet_service import WalletService
from services.transaction_service import TransactionService

store = SQLiteStore()
user_service = UserService(store)
txn_service = TransactionService(store)

def menu():
    while True:
        print("\n--- Digital Wallet Menu ---")
        print("1. Create Wallet")
        print("2. Add Money")
        print("3. Spend Money")
        print("4. Transfer Money")
        print("5. View Balance")
        print("6. View Transactions")
        print("7. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == '1':
            name = input("Enter name: ").lower()
            if user_service.create_wallet(name):
                print(f"Wallet created for {name}")
            else:
                print("Wallet already exists.")

        elif choice == '2':
            name = input("Enter name: ").lower()
            user = user_service.get_user(name)
            if user:
                amount = float(input("Enter amount to add: "))
                WalletService(user, store).add_money(amount)
                print("Money added.")
            else:
                print("Wallet not found.")

        elif choice == '3':
            name = input("Enter name: ").lower()
            user = user_service.get_user(name)
            if user:
                amount = float(input("Enter amount to spend: "))
                try:
                    WalletService(user, store).spend_money(amount)
                    print("Money spent.")
                except ValueError as e:
                    print("Error", e)
            else:
                print("Wallet not found.")

        elif choice == '4':
            sender_name = input("Sender name: ").lower()
            receiver_name = input("Receiver name: ").lower()
            amount = float(input("Enter amount to transfer: "))
            sender = user_service.get_user(sender_name)
            receiver = user_service.get_user(receiver_name)
            if sender and receiver:
                try:
                    txn_service.transfer(sender, receiver, amount)
                    print("Money transferred.")
                except ValueError as e:
                    print("Error", e)
            else:
                print("One or both wallets not found.")

        elif choice == '5':
            name = input("Enter name: ").lower()
            user = user_service.get_user(name)
            if user:
                print(f"Balance for {name}: ₹{user.balance}")
            else:
                print("Wallet not found.")

        elif choice == '6':
            name = input("Enter name: ").lower()
            txns = store.get_transactions(name)
            if txns:
                print(f"Transactions for {name}:")
                for from_user, to_user, amount, txn_type in txns:
                    print(f"{txn_type} | From: {from_user} To: {to_user} ₹{amount}")
            else:
                print("No transactions found.")

        elif choice == '7':
            break

if __name__ == "__main__":
    menu()

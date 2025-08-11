# Digi Wallet System

## 📌 Overview
The **Digi Wallet System** is a console-based application that simulates the basic operations of a digital wallet. It allows users to create accounts, manage transactions, and track wallet balances in real-time. The project follows the **MVC (Model-View-Controller)** architecture and is built with Python for easy extensibility.  
Initially, it runs entirely in memory, with an option to upgrade to **SQLite database** for persistent storage.

---

## ✨ Features
- **User Management**
  - Create a new user
  - View user details
- **Wallet Management**
  - Check balance
  - Add funds
  - Withdraw funds
- **Transaction Management**
  - Record transactions
  - View transaction history
- **MVC Structure**
  - Organized into `models`, `services`, and `storage`
- **Storage Flexibility**
  - SQLite database support for persistent storage

---

## 🛠 Technologies Used
- **Python 3.x**
- **SQLite** 

---

## 📂 Project Structure
```
Digi-Wallet-System/
│
├── models/
│   ├── transaction.py
│   └── user.py
│
├── services/
│   ├── transaction_service.py
│   ├── user_service.py
│   └── wallet_service.py
│
├── storage/
│   └── sqlite_store.py
│
├── main.py
└── README.md
```

---

## 🚀 Installation & Usage

### 1️⃣ Clone the repository
```bash
git clone https://github.com/sriram070904/Digi-Wallet-System.git
cd Digi-Wallet-System
```

### 2️⃣ Run the application (In-Memory Version)
```bash
python main.py
```

### 3️⃣ Run with SQLite Database
- Uncomment and configure the `SQLiteStore()` line in `main.py`.
- Make sure `sqlite_store.py` is properly set up to create necessary tables.
```bash
python main.py
```

---

## 📖 Example Flow
```
Welcome to Digi Wallet!
1. Create User
2. Add Funds
3. Withdraw Funds
4. Check Balance
5. View Transactions
6. Exit

Enter your choice: 1
Enter name: John Doe
User created successfully with ID: U1001
```

---

## 🔮 Future Enhancements
- Add password authentication for users
- Support for multiple currencies
- Web interface for better accessibility
- Transaction filtering (by date, type, etc.)

---

## 👨‍💻 Author
**Sriram**  
[GitHub Profile](https://github.com/sriram070904)

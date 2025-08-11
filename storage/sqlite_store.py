import sqlite3

class SQLiteStore:
    def __init__(self, db_name="wallet.db"):
        self.conn = sqlite3.connect(db_name)
        self.create_tables()

    def create_tables(self):
        cursor = self.conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE,
                balance REAL DEFAULT 0
        );
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                from_user_id INTEGER,
                to_user_id INTEGER,
                amount REAL,
                txn_type TEXT,
                FOREIGN KEY(from_user_id) REFERENCES users(id),
                FOREIGN KEY(to_user_id) REFERENCES users(id)
        );
        """)

        self.conn.commit()

    def user_exists(self, name):
        cursor = self.conn.cursor()
        cursor.execute("SELECT 1 FROM users WHERE name=?", (name,))
        return cursor.fetchone() is not None

    def create_user(self, name):
        cursor = self.conn.cursor()
        cursor.execute("INSERT INTO users (name) VALUES (?)", (name,))
        self.conn.commit()

    def get_user(self, name):
        cursor = self.conn.cursor()
        cursor.execute("SELECT name, balance FROM users WHERE name=?", (name,))
        return cursor.fetchone()

    def update_balance(self, name, balance):
        cursor = self.conn.cursor()
        cursor.execute("UPDATE users SET balance=? WHERE name=?", (balance, name))
        self.conn.commit()

    def insert_transaction(self, from_user, to_user, amount, txn_type):
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT INTO transactions (from_user, to_user, amount, txn_type)
            VALUES (?, ?, ?, ?)
        """, (from_user, to_user, amount, txn_type))
        self.conn.commit()

    def get_transactions(self, name):
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT from_user, to_user, amount, txn_type FROM transactions
            WHERE from_user=? OR to_user=?
        """, (name, name))
        return cursor.fetchall()

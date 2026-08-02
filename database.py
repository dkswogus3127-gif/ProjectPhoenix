import sqlite3
import os


class Database:

    def __init__(self):
        os.makedirs("data", exist_ok=True)

        self.conn = sqlite3.connect("data/phoenix.db")
        self.cursor = self.conn.cursor()

        print("Database 연결 완료")

    def close(self):
        self.conn.close()
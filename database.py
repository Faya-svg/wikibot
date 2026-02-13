import sqlite3 as sql

class Database:
    def __init__(self,database_name):
        self.database_name = database_name
        self.connect = sql.connect(self.database_name)
        self.cursor = self.connect.cursor()
        self.create_table()


    def create_table(self):
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS wikipedia(
        id INTEGER PRIMARY KEY,
        title TEXT,
        text TEXT
        )""")
        self.connect.commit()

    def insert_info(self,title,text):
        self.cursor.execute("""INSERT INTO wikipedia(title,text) VALUES(?,?)""",(title,text))
        self.connect.commit()
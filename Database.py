import sqlite3
import os
import shutil

def auto_create_database():
    base_path = os.path.abspath(".")
    database_path = os.path.join(base_path,"My db")
    database_file = os.path.join(database_path,"My_database.db")
    if not os.path.exists(database_path):
        os.makedirs(database_path)
        sqlite3.connect(database_file)
        print("data base folder created")
    return database_path

class Database_manager:
    def __init__(self):
        self.database_file = auto_create_database()
        self.create_table()
    
    def create_table(self,text):
        with sqlite3.connect(self.database_file) as con:
            cursor = con.cursor()
            try:
                cursor.execute("""CREATE TABLE IF NOR EXISTS users
                               user_id INTEGER AUTOINCREMENT PRIMARY KEY
                               speech TEXT
                               """)
            except Exception as e:
                print(e)

    def insert_data(self,text):
        with sqlite3.connect(self.database_file) as con:
            cursor = con.cursor()
            try:
                cursor.execute("INSERT INTO users (speech) VALUES (?)",(text,))
                con.commit()
                con.close()
            except Exception as e:
                print(e)


auto_create_database()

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
    
    def recoded_data(self):
        with sqlite3.connect(self.database_file) as con:
            cursor = con.cursor()
            

auto_create_database()

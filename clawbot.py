import sqlite3

# === Step 1: Create or open the database ===
try:
    db = sqlite3.connect("clawabot.db")
    cursor = db.cursor()
    print("Database opened successfully.")
except:
    print("Failed to create or open database.")
    exit()

# === Step 2: Create 'users' table ===
user_table = """
CREATE TABLE IF NOT EXISTS users (
    user_id TEXT PRIMARY KEY,
    speech TEXT
);
"""

try:
    cursor.execute(user_table)
    print("Table 'users' is ready.")
except:
    print("Failed to create 'users' table.")

# === Step 3: Create 'bot' table ===
bot_table = """
CREATE TABLE IF NOT EXISTS bot (
    bot_id TEXT PRIMARY KEY,
    speech TEXT
);
"""

try:
    cursor.execute(bot_table)
    print("Table 'bot' is ready.")
except:
    print("Failed to create 'bot' table.")

# === Step 4: Insert sample data ===
cursor.execute("INSERT OR IGNORE INTO users (user_id, speech) VALUES (?, ?)", 
               ("user123", "Hello, bot!"))

cursor.execute("INSERT OR IGNORE INTO bot (bot_id, speech) VALUES (?, ?)", 
               ("bot1", "Hello, user!"))

db.commit()

# === Step 5: Display both tables ===
print("\nUsers Table:")
cursor.execute("SELECT * FROM users")
rows = cursor.fetchall()

print("User ID | Speech")
for row in rows:
    print(row[0], "|", row[1])

print("\nBot Table:")
cursor.execute("SELECT * FROM bot")
rows = cursor.fetchall()

print("Bot ID | Speech")
for row in rows:
    print(row[0], "|", row[1])

# Close connection
db.close()
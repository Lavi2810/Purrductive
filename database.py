import sqlite3
def connect_db():
    return sqlite3.connect("Purrductive.db")

def init_db():
    conn=connect_db()
    cursor=conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS pet (id INTEGER PRIMARY KEY,
        name TEXT, 
        fur_colour TEXT, 
        satisfaction REAL, 
        food_level REAL)''')


    cursor.execute('''CREATE TABLE IF NOT EXISTS tasks(
                      id INTEGER PRIMARY KEY AUTOINCREMENT,
                      name TEXT, 
                      priority TEXT, 
                      is_completed BOOLEAN)
                   ''')

    conn.commit()
    conn.close()

def save_pets(pet):
    conn=connect_db()
    cursor=conn.cursor()

    cursor.execute("DELETE FROM pet")

    cursor.execute('''INSERT INTO pet (id, name, fur_colour, satisfaction, food_level) VALUES (1, ?, ?, ?, ?)''',(pet.name, pet.fur_colour, pet.satisfaction, pet.food_level))
    conn.commit()
    conn.close()

def load_pets():
    conn=connect_db()
    cursor=conn.cursor()
    cursor.execute("SELECT name, fur_colour, satisfaction, food_level FROM pet WHERE id=1")
    row=cursor.fetchone()

    conn.close()
    return row




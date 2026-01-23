# pip install mysql-connector-python
# pip install pymysql (alternatyva jei pirmas variantas neveikia)

import mysql.connector

DB_CONFIG = {
    'host':'localhost', #127.0.0.1 alternatyva rasymui "localhost" ;)
    'port': 3306,
    'user':'root',
    'password':"Kalendorius+789",
    'database':'augintiniu_registras'
            }

headers = ['id','name','species','birth_year']
def get_conn():
    return mysql.connector.connect(**DB_CONFIG)

def load_pets():
    conn = get_conn()
    cur = conn.cursor(dictionary=True)
    cur.execute('select * from augintiniai')
    pets = cur.fetchall()
    cur.close()
    conn.close()
    # print(rows)  # viskas kas zemiau funkcijoje yra tam, kad rezulata paverstu listu su dictionariais. veikia ir be to
    #pets_list = []
    #for row in rows:
        #pet = {}
        #for col_num in range(len(headers)):
            #pet[headers[col_num]] = str(row[col_num])
        #pets_list.append(pet)
    return pets

def print_info():
    print("--------------------------------------------------------------------------")
    print("1. Parodyti augintinių sąrašą")
    print("2. Pridėti augintinį")
    print("3. Redaguoti augintinių sąrašą")
    print("4. Ištrinti augintinį")
    print("5. Uždaryti")
    print("-----------------------------Pasirinkite:---------------------------------")

def print_pets():
    pets = load_pets()
    for pet in pets:
        print(f"{pet['id']}. Augintinio vardas: {pet['name']}. Rūšis: {pet['species']}. Gimimo metai: {pet['birth_year']}")

def create_pet():
    print('Augintinio pridėjimas:')
    print("Įveskite augintinio vardą")
    name = input()
    print("Įveskite augintinio rūšį")
    species = input()
    print('Įveskite augintinio gimimo metus')
    birth_year = input()
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("INSERT INTO augintiniai (name, species, birth_year) VALUES (%s, %s, %s)",
                (name, species, birth_year))
    conn.commit()
    cur.close()
    conn.close()

def edit_pet():
    print('Redaguoti augintinių sąrašą')
    print("Iveskite augintinio id, kurį norite redaguoti")
    edit_id = input()
    conn = get_conn()
    cur = conn.cursor(dictionary=True)
    cur.execute(
        "SELECT * FROM augintiniai WHERE id = %s",
        (edit_id,))
    row = cur.fetchone()

    if row:
        print(f"Augintinio vardas: {row['name']} Rūšis:{row['species']}, gimimo metai: {row['birth_year']}")
        print("Įveskite augintinio vardą")
        name = input()
        print("Įveskite augintinio rūšį")
        species = input()
        print("Įveskite augintinio gimimo metus")
        birth_year = input()
        cur = conn.cursor()
        cur.execute(
            "UPDATE augintiniai SET name = %s, species = %s, birth_year = %s WHERE id = %s",
            (name, species, birth_year, edit_id)
        )
        conn.commit()
        cur.close()
        conn.close()
    else:
        print("Augintinio su tokiu id nėra")

def delete_pet():
    print("Ištrinti augintinį")
    print("Įveskite augintinio id, kurį norite ištrinti")
    del_id = input()
    conn = get_conn()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT name FROM augintiniai WHERE id = %s", (del_id,))
    row = cur.fetchone()
    if row:
        print(f"Ištrinamas augintinis: {row['name']}")
        cur.execute("DELETE FROM augintiniai WHERE id = %s",
                    (del_id,))
        conn.commit()
    else:
        print("Augintinio su tokiu id nėra")

    cur.close()
    conn.close()
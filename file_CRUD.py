import csv
import os

headers = ['id','name','species','birth_year']

def load_pets():
    if not os.path.exists('my_pets_list.csv'):
        return []
    with open('my_pets_list.csv',mode='r', encoding='utf-8') as file:
        return list(csv.DictReader(file))

def save_pets(pets):
    with open("my_pets_list.csv",mode="w", newline='', encoding="utf-8") as file:
        writer = csv.DictWriter(file,fieldnames=headers)
        writer.writeheader()
        writer.writerows(pets)
pets = load_pets()
id_counter = int(pets[-1]["id"]) if len(pets) > 0 else 0

def print_info():
    print("--------------------------------------------------------------------------")
    print("1. Parodyti augintinių sąrašą")
    print("2. Pridėti augintinį")
    print("3. Redaguoti augintinių sąrašą")
    print("4. Ištrinti augintinį")
    print("5. Uždaryti")
    print("-----------------------------Pasirinkite:---------------------------------")

def print_pets():
    for pet in pets:
        print(f"{pet['id']}. Augintinio vardas: {pet['name']}. Rūšis: {pet['species']}. Gimimo metai: {pet['birth_year']}")

def create_pet():
    global id_counter
    print('Augintinio pridėjimas:')
    print("Įveskite augintinio vardą")
    name = input()
    print("Įveskite augintinio rūšį")
    species = input()
    print('Įveskite augintinio gimimo metus')
    birth_year = input()
    id_counter += 1
    pet = {
        'id': str(id_counter),
        'name': name,
        'species': species,
        'birth_year': birth_year
    }
    pets.append(pet)
    save_pets(pets)


def edit_pet():
    print('Redaguoti augintinių sąrašą')
    print("Iveskite augintinio id, kurį norite redaguoti")
    edit_id = input()
    found = False
    for pet in pets:
        if edit_id == str(pet['id']):
            print(f"{pet['id']}. Augintinio vardas: {pet['name']}. Rūšis: {pet['species']}. Gimimo metai: {pet['birth_year']}")
            print("Įveskite augintinio vardą")
            pet['name'] = input()
            print("Įveskite augintinio rūšį")
            pet['species'] = input()
            print('Įveskite augintinio gimimo metus')
            pet['birth_year'] = input()
            found = True
            break
    if not found:
            print("Augintinio su tokiu id nera")
    else:
        save_pets(pets)

def delete_pet():
    print('Ištrinti augintinį')
    print("Įveskite augintinio id, kurį norite ištrinti")
    del_id = input()
    found = False
    for pet in pets:
        if del_id == str(pet['id']):
            print(f"{pet['id']}. Ištrinamas: Augintinio vardas: {pet['name']}. Rūšis: {pet['species']}. Gimimo metai: {pet['birth_year']}")
            pets.remove(pet)
            found = True
            break
    if not found:
        print("Augintinio su tokiu id nėra")
    else:
        save_pets(pets)
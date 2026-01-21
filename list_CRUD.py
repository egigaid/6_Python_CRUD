from list_demo_data import load_pets
id_counter = 4
pets = load_pets()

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
    print('Augintinio pridėjimas:')
    print("Įveskite augintinio vardą")
    name = input()
    print("Įveskite augintinio rūšį")
    species = input()
    print('Įveskite augintinio gimimo metus')
    birth_year = input()
    global id_counter
    id_counter += 1
    pet = {
        'id': id_counter,
        'name': name,
        'species': species,
        'birth_year': birth_year,
    }
    pets.append(pet)


def edit_pet():
    print('Redaguoti augintinių sąrašą')
    print("Iveskite augintinio id, kurį norite redaguoti")
    edit_id = input()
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
        print("Įrašo su tokiu id nėra")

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
        print("Įrašo su tokiu id nėra")

def load_default_data():
    return[
    {
        'id': 1,
        "name":"Raine",
        "species":"kate",
        "birth_year":2010,
    },
    {
        'id': 2,
        "name":"Juode",
        "species":"kate",
        "birth_year":2011,
    },
    {
        'id': 3,
        "name":"Meda",
        "species":"suo",
        "birth_year":2024,
    },
    {
        'id': 4,
        "name":"Flika",
        "species":"suo",
        "birth_year":2018,
    }
]

def print_info():
    print("--------------------------------------------------------------------------")
    print("1. Parodyti augintinių sąrašą")
    print("2. Pridėti augintinį")
    print("3. Redaguoti augintinių sąrašą")
    print("4. Ištrinti augintinį")
    print("5. Uždaryti")
    print("-----------------------------Pasirinkite:---------------------------------")

def print_pets(my_pets):
    for pet in my_pets:
        print(f'{pet['id']}. Augintinio vardas: {pet['name']}. Rūšis: {pet['species']}. Gimimo metai: {pet['birth_year']}')

def create_pet(my_pets,id_counter):
    print('Augintinio pridėjimas:')
    print("Įveskite augintinio vardą")
    name = input()
    print("Įveskite augintinio rūšį")
    species = input()
    print('Įveskite augintinio gimimo metus')
    birth_year = input()
    id_counter += 1
    pet = {
        'id': id_counter,
        'name': name,
        'species': species,
        'birth_year': birth_year,
    }
    my_pets.append(pet)
    return id_counter

def edit_pet(my_pets):
    print('Redaguoti augintinių sąrašą')
    print("Iveskite augintinio id, kurį norite redaguoti")
    edit_id = input()
    for pet in my_pets:
        if edit_id == str(pet['id']):
            print(f'{pet['id']}. Augintinio vardas: {pet['name']}. Rūšis: {pet['species']}. Gimimo metai: {pet['birth_year']}')
            print("Įveskite augintinio vardą")
            pet['name'] = input()
            print("Įveskite augintinio rūšį")
            pet['species'] = input()
            print('Įveskite augintinio gimimo metus')
            pet['birth_year'] = input()
            break

def delete_pet(my_pets):
    print('Ištrinti augintinį')
    print("Įveskite augintinio id, kurį norite ištrinti")
    del_id = input()
    for pet in my_pets:
        if del_id == str(pet['id']):
            print(f'{pet['id']}. Ištrinamas: Augintinio vardas: {pet['name']}. Rūšis: {pet['species']}. Gimimo metai: {pet['birth_year']}')
            my_pets.remove(pet)
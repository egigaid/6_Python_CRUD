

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
    print("1. Parodyti augintiniu sarasa")
    print("2. Prideti augintini")
    print("3. Redaguoti augintiniu sarasa")
    print("4. Istrinti augintini")
    print("5. Uzdaryti")
    print("-----------------------------Pasirinkite:---------------------------------")



def print_pets(my_pets):
    for pet in my_pets:
        print(f'{pet['id']}. Augintinio vardas {pet['name']}. Rusis: {pet['species']}. Gimimo metai: {pet['birth_year']}')


def create_pet(my_pets,id_counter):
    print('Augintinio pridejimas:')
    print("Iveskite augintinio varda")
    name = input()
    print("Iveskite augintinio rusi")
    species = input()
    print('Iveskite augintinio gimimo metus')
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
    print('Redaguoti augintiniu sarasa')
    print("Iveskite id augintinio, kuri norite redaguoti")
    edit_id = input()
    for pet in my_pets:
        if edit_id == str(pet['id']):
            print(f'{pet['id']}. Augintinio vardas {pet['name']}. Rusis: {pet['species']}. Gimimo metai: {pet['birth_year']}')
            print("Iveskite augintinio varda")
            pet['name'] = input()
            print("Iveskite augintinio rusi")
            pet['species'] = input()
            print('Iveskite augintinio gimimo metus')
            pet['birth_year'] = input()
            break

def delete_pet(my_pets):
    print('Istrinti augintini')
                print("Iveskite augintinio id, kuri norite istrinti")
                del_id = input()
                for pet in my_pets:
                    if del_id == str(pet['id']):
                        print(f'{pet['id']}. Istrinamas: Augintinio vardas {pet['name']}. Rusis: {pet['species']}. Gimimo metai: {pet['birth_year']}')
                        my_pets.remove(pet)
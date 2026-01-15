from listCRUD import *

my_pets = load_default_data()

id_counter = 4

while True:
    print_info()
    ivestis = input()

    match ivestis:
        case "1":
            print_pets(my_pets)

        case "2":
            create_pet(my_pets, id_counter)

        case "3":
            edit_pet(my_pets)

        case "4":
            delete_pet(my_pets)

        case "5":
            print('Iseiti is programos')
            break















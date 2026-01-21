from list_CRUD import *

while True:
    print_info()
    ivestis = input()
    match ivestis:
        case "1":
            print_pets()
        case "2":
            create_pet()
        case "3":
            edit_pet()
        case "4":
            delete_pet()
        case "5":
            print("Iseiti is programos")
            break

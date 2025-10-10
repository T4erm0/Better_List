user_list = []
user_choice = ""
#Get the users choice

def menu():
    print("\nWhat would you like to do to your TODO list!")
    print("1. Append to list")
    print("2. Insert into the list")
    print("3. Check if something is in the list")
    print("4. Delete something")
    print("5  Show whole list")
    print("6. Exit\n")
    choice_number = int(input("Your choice: "))
    return choice_number

def list_append():
    append_string = input("\nWhat would you like to append: ")
    user_list.append(append_string)
    print("Appended!")
    
    
#Insert
def list_insert():
    insert_string = input("\nWhat would you like to append: ")
    insert_place = int(input("Where would you like to add this: "))
    
    #Check if the insert value exists in the list
    if len(user_list) >= (insert_place - 1):
        user_list.insert(insert_place, insert_string)
        print("Inserted")
    else:
        print("The index does not exist")
        
    print(user_list)

def check_if_in_list():
    check_string = input("\nWhat would you like to check?: ")
    if check_string in user_list:
        return("FOUND!")
    else:
        return("Not Found :(")
    
    
    
    
while(user_choice != 6):
    user_choice = menu()
    if user_choice == 1:
        list_append()
    elif user_choice == 2:
        list_insert()
    elif user_choice == 3:
        print(check_if_in_list())
        
print("Bye")

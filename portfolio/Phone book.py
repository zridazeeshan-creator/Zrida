import sys
def initial_phonebook():
    rows, cols = int(input("Please enter initial numbers of contacts: ")), 5
    phonebook = []
    print(phonebook)
    for i in range(rows):
        print("\nEnter contact %d details in the following order (ONLY):" % (i + 1))
        print("NOTE: * indicates mendatory fields")
        temp =[]
        for j in range (cols):
            if j == 0:
                temp.append(input("Enter Name*: "))
                if temp[j] == '' or temp[j] == ' ':
                    
                    sys.exit()
            if j == 1:
                temp.append(input("Enter Number*: "))
            if j == 2:
                temp.append(str(input("Enter e-mail address: ")))
                if temp[j] == '' or temp[j] == ' ':
                    temp[j] = None
            if j == 3:
                 temp.append(str(input("Enter date of birth(dd/mm/yy) ")))
                 if temp[j] == '' or temp[j] == ' ':
                    temp[j] = None
            if j == 4:
                temp.append(str(input("Enter category(Family, Friends, Work, Others): ")))
                if temp[j] == '' or temp[j] == ' ':
                    temp[j] = None
        phonebook.append(temp)
    print(phonebook)
    return phonebook
def menu():
    print("*****************************************************************************")
    print("\t\t\tSMART DIRECTORY")
    print("*****************************************************************************")
    print("1. Add a new contact")
    print("2. Remove an existing contact")
    print("3. Search for a contact")
    print("4. Display all contacts")
    print("5. Exit phonebook")
    choice = int(input("please enter your choice "))
    return choice
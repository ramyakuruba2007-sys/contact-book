# Cantact book
contacts={}
while True:
    print("\n1.Add Contact")
    print("\n2.View Contacts")
    print("\n3.Search Contact")
    print("\n4.Exit")
    choice=input("Choose option: ")
    if choice=="1":
        name=input("Enter name: ")
        phone=input("Enter phone number: ")

        contacts[name]=phone
        print("Contact saved!")
    elif choice=="2":
        print("\nCantacts:")
        for name,phone in contacts.items():
            print(name,":",phone)
    elif choice=="3":
        name=input("Search name:")
        if name in contacts:
            print("Phone:",contacts[name])
        else:
            print("Contacts not found")
    elif choice=="4":
        print("Goodbye!")
        break
    else:
        print("invaild choice")

    
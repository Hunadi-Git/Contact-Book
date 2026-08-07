contacts = []

def add_contact():
 name = input("Enter name: ")
 phone = input("Enter phone no.: ")
 email = input("Enter email address: ")

 contact = {
        "name" : name,
        "phone" : phone,
        "email" : email
}
 contacts.append(contact)
 print("Contact added successfully!")


def search_contact(name):
    for contact in contacts:
        if contact["name"].lower() == name.lower():
         return contact
        
    return None

def delete_contact(name):
    for contact in contacts:
        if contact["name"].lower() == name.lower():
            contacts.remove(contact)
            return True

    return False

while True:
    print("\nContact Book")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Delete Contact")
    print("4. View All")
    print("5. Exit")

    
    try:
        choice = int(input("Enter choice: "))
    except ValueError:
        print("Invalid input. Please enter a number from 1 to 5.")
        continue

    if choice == 1:
       add_contact()

    elif choice == 2:
       name = input("Enter name: ")
       result = search_contact(name)
       if result:
          print(result)
       else:
          print("Contact not found")

    elif choice == 3:
       name = input("Enter name to delete: ")
       if delete_contact(name):
          print("Contact deleted")
       else:
          print("Contact not found")

    elif choice == 4:
        if not contacts:
            print("No contacts found.")
        else:
            for contact in contacts:
                print(f"\nName: {contact['name']}")
                print(f"Phone: {contact['phone']}")
                print(f"Email: {contact['email']}")
   
    elif choice == 5:
        print("Thank you and goodbye!")
        break

    else:
       print("Invalid")
    
   
       

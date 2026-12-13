
# PHONE BOOK APPLICATION

contacts = {}

# Function to add a contact
def add_contact():
    name = input("Enter contact name: ").strip()
    number = input("Enter phone number: ").strip()

    if name == "" or number == "":
        print("Name and phone number cannot be empty.")
    else:
        contacts[name] = number
        print("Contact added successfully!")


# Function to search for a contact
def search_contact():
    name = input("Enter name to search: ").strip()

    if name in contacts:
        print("Contact Found!")
        print("Name:", name)
        print("Phone Number:", contacts[name])
    else:
        print("Contact not found.")


# Function to update a contact
def update_contact():
    name = input("Enter name to update: ").strip()

    if name in contacts:
        new_number = input("Enter new phone number: ").strip()

        if new_number == "":
            print("Phone number cannot be empty.")
        else:
            contacts[name] = new_number
            print("Contact updated successfully!")
    else:
        print("Contact not found.")


# Function to delete a contact
def delete_contact():
    name = input("Enter name to delete: ").strip()

    if name in contacts:
        del contacts[name]
        print("Contact deleted successfully!")
    else:
        print("Contact not found.")


# Main menu
while True:
    print("\n===== PHONE BOOK MENU =====")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ").strip()

    if choice == "1":
        add_contact()

    elif choice == "2":
        search_contact()

    elif choice == "3":
        update_contact()

    elif choice == "4":
        delete_contact()

    elif choice == "5":
        print("Thank you for using the Phone Book!")
        break

    else:
        print("Invalid choice! Please select 1 to 5.")


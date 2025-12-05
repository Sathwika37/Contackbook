import json
import os

CONTACT_FILE = "contacts.json"

# ----------------------- LOAD CONTACTS -----------------------
def load_contacts():
    if os.path.exists(CONTACT_FILE):
        with open(CONTACT_FILE, "r") as file:
            return json.load(file)
    return {}   # Empty dictionary if no file exists


# ----------------------- SAVE CONTACTS -----------------------
def save_contacts(contacts):
    with open(CONTACT_FILE, "w") as file:
        json.dump(contacts, file, indent=4)
    print("Contacts saved successfully!\n")


# ----------------------- ADD CONTACT ------------------------
def add_contact(contacts):
    while True:
        name = input("Enter name: ").strip()
        phone = input("Enter phone number: ").strip()
        email = input("Enter email: ").strip()

        contacts[name] = {"phone": phone, "email": email}
        print(f"{name} added!")

        more = input("Add another contact? (yes/no): ").lower()
        if more != "yes":
            break

# ----------------------- UPDATE CONTACT ---------------------
def update_contact(contacts):
    name = input("Enter the name to update: ").strip()
    if name in contacts:
        print("1. Update Phone")
        print("2. Update Email")
        choice = input("Choose field to update: ")

        if choice == "1":
            contacts[name]["phone"] = input("Enter new phone: ").strip()
        elif choice == "2":
            contacts[name]["email"] = input("Enter new email: ").strip()
        else:
            print("Invalid choice!")

        print(f"{name}'s contact updated!\n")
    else:
        print("Contact not found!\n")


# ----------------------- DELETE CONTACT ----------------------
def delete_contact(contacts):
    name = input("Enter the name to delete: ").strip()
    if name in contacts:
        contacts.pop(name)
        print(f"{name} deleted successfully!\n")
    else:
        print("Contact not found!\n")


# ----------------------- SEARCH CONTACT ----------------------
def search_contact(contacts):
    name = input("Enter name to search: ").strip()
    if name in contacts:
        print("\n--- Contact Found ---")
        print(f"Name: {name}")
        print(f"Phone: {contacts[name]['phone']}")
        print(f"Email: {contacts[name]['email']}\n")
    else:
        print("Contact not found!\n")


# ----------------------- DISPLAY ALL CONTACTS -----------------
def display_contacts(contacts):
    if not contacts:
        print("No contacts to display!\n")
        return

    print("\n--- All Contacts ---")
    for name, info in contacts.items():
        print(f"Name: {name}")
        print(f"Phone: {info['phone']}")
        print(f"Email: {info['email']}")
        print("----------------------")
    print()

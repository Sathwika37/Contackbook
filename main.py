from contact_book import (
    load_contacts, save_contacts, add_contact, update_contact,
    delete_contact, search_contact, display_contacts
)


def main():
    contacts = load_contacts()

    while True:
        print("===== CONTACT BOOK =====")
        print("1. Add Contact")
        print("2. Update Contact")
        print("3. Delete Contact")
        print("4. Search Contact")
        print("5. Display All Contacts")
        print("6. Save & Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            update_contact(contacts)
        elif choice == "3":
            delete_contact(contacts)
        elif choice == "4":
            search_contact(contacts)
        elif choice == "5":
            display_contacts(contacts)
        elif choice == "6":
            save_contacts(contacts)
            break
        else:
            print("Invalid choice!\n")


if __name__ == "__main__":
    main()

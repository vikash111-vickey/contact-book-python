
import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "contacts.json"


class ContactBook:
    """Manage contacts using JSON file storage."""

    def __init__(self):
        self.contacts = self.load_contacts()

    def load_contacts(self):
        """Load contacts from JSON."""
        DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

        if not DATA_FILE.exists():
            DATA_FILE.write_text("[]", encoding="utf-8")

        try:
            with open(DATA_FILE, "r", encoding="utf-8") as file:
                contacts = json.load(file)

            if not isinstance(contacts, list):
                print("Warning: Invalid contact database.")
                return []

            return contacts

        except json.JSONDecodeError:
            print("Warning: Contact database is corrupted.")
            return []

    def save_contacts(self):
        """Save contacts to JSON."""
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(self.contacts, file, indent=4)

    def add_contact(self, name, phone, email):
        """Add a new contact."""

        name = name.strip()
        phone = phone.strip()
        email = email.strip()

        if not name or not phone or not email:
            print("All fields are required.")
            return False

        if not phone.isdigit() or len(phone) < 7:
            print("Enter a valid phone number.")
            return False

        if "@" not in email or "." not in email.split("@")[-1]:
            print("Enter a valid email address.")
            return False

        for contact in self.contacts:
            if contact["phone"] == phone:
                print("This phone number already exists.")
                return False

        new_id = max(
            (contact["id"] for contact in self.contacts),
            default=0
        ) + 1

        contact = {
            "id": new_id,
            "name": name,
            "phone": phone,
            "email": email
        }

        self.contacts.append(contact)
        self.save_contacts()

        print("Contact added successfully!")
        return True

    def view_contacts(self):
        """Display all contacts."""

        print("\n========== ALL CONTACTS ==========")

        if not self.contacts:
            print("No contacts found.")
            return

        print("-" * 75)
        print(
            f"{'ID':<5}{'NAME':<22}"
            f"{'PHONE':<17}{'EMAIL'}"
        )
        print("-" * 75)

        for contact in self.contacts:
            print(
                f"{contact['id']:<5}"
                f"{contact['name']:<22}"
                f"{contact['phone']:<17}"
                f"{contact['email']}"
            )

        print("-" * 75)

    def search_contact(self, keyword):
        """Search by name or phone number."""

        keyword = keyword.strip().lower()

        results = [
            contact for contact in self.contacts
            if keyword in contact["name"].lower()
            or keyword in contact["phone"].lower()
        ]

        if not results:
            print("No matching contacts found.")
            return []

        print("\n--- SEARCH RESULTS ---")

        for contact in results:
            print(
                f"ID: {contact['id']} | "
                f"Name: {contact['name']} | "
                f"Phone: {contact['phone']} | "
                f"Email: {contact['email']}"
            )

        return results

    def update_contact(self, contact_id, name, phone, email):
        """Update an existing contact."""

        contact = next(
            (c for c in self.contacts if c["id"] == contact_id),
            None
        )

        if contact is None:
            print("Contact ID not found.")
            return False

        name = name.strip()
        phone = phone.strip()
        email = email.strip()

        if not name or not phone or not email:
            print("All fields are required.")
            return False

        if not phone.isdigit() or len(phone) < 7:
            print("Enter a valid phone number.")
            return False

        if "@" not in email or "." not in email.split("@")[-1]:
            print("Enter a valid email address.")
            return False

        for other in self.contacts:
            if other["id"] != contact_id and other["phone"] == phone:
                print("Another contact already uses this phone number.")
                return False

        contact["name"] = name
        contact["phone"] = phone
        contact["email"] = email

        self.save_contacts()
        print("Contact updated successfully!")
        return True

    def delete_contact(self, contact_id):
        """Delete a contact."""

        for contact in self.contacts:
            if contact["id"] == contact_id:
                self.contacts.remove(contact)
                self.save_contacts()
                print("Contact deleted successfully!")
                return True

        print("Contact ID not found.")
        return False


def main():
    book = ContactBook()

    while True:
        print("\n========== CONTACT BOOK ==========")
        print("1. Add Contact")
        print("2. View All Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")
        print("==================================")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            name = input("Enter name: ")
            phone = input("Enter phone number: ")
            email = input("Enter email: ")

            book.add_contact(name, phone, email)

        elif choice == "2":
            book.view_contacts()

        elif choice == "3":
            keyword = input("Enter name or phone to search: ")
            book.search_contact(keyword)

        elif choice == "4":
            try:
                contact_id = int(input("Enter contact ID: "))
            except ValueError:
                print("Invalid contact ID.")
                continue

            name = input("Enter updated name: ")
            phone = input("Enter updated phone: ")
            email = input("Enter updated email: ")

            book.update_contact(contact_id, name, phone, email)

        elif choice == "5":
            try:
                contact_id = int(input("Enter contact ID to delete: "))
            except ValueError:
                print("Invalid contact ID.")
                continue

            confirm = input("Are you sure? (y/n): ").strip().lower()

            if confirm == "y":
                book.delete_contact(contact_id)
            else:
                print("Deletion cancelled.")

        elif choice == "6":
            print("Thank you for using Contact Book!")
            break

        else:
            print("Invalid choice. Select between 1 and 6.")


if __name__ == "__main__":
    main()

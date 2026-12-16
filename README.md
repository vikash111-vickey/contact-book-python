
# Contact Book 📒

A Python-based command-line Contact Book application that allows users to store, search, update and delete contact information.

## Features

- Add new contacts
- View all saved contacts
- Search contacts by name or phone number
- Update contact information
- Delete contacts
- Prevent duplicate phone numbers
- Validate basic phone and email formats
- Persistent JSON storage

## Tech Stack

- Python 3
- Object-Oriented Programming
- JSON
- File Handling
- CRUD Operations
- Unittest

## Project Structure

```text
07_Contact_Book/
│
├── src/
│   ├── __init__.py
│   └── contact_book.py
│
├── data/
│   └── contacts.json
│
├── tests/
│   └── test_contact_book.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Open the project directory:

```bash
cd 07_Contact_Book
```

Run the application:

```bash
python -m src.contact_book
```

## Run Tests

```bash
python -m unittest discover -s tests -v
```

## Concepts Learned

- Classes and objects
- Constructors and methods
- JSON data storage
- CRUD operations
- Searching using Python
- Exception handling
- Unit testing

## Future Improvements

- Contact profile pictures
- Sort contacts alphabetically
- Export contacts to CSV
- Import contacts from CSV
- Graphical user interface

## Author

Yukthashree G R

Computer Science and Engineering (AI & ML)

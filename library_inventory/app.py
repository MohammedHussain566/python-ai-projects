import json


BOOKS_FILE = "books.json"


def load_books():
    """
    Loads books from JSON file.
    """
    try:
        with open(BOOKS_FILE, "r") as file:
            return json.load(file)
    except:
        return []


def save_books(books):
    """
    Saves books to JSON file.
    """
    with open(BOOKS_FILE, "w") as file:
        json.dump(books, file, indent=4)


def add_book():
    """
    Adds a new book.
    """

    title = input("Enter book title: ")
    author = input("Enter author name: ")
    year = int(input("Enter published year: "))

    if year > 2026:
        print("❌ Year cannot be in the future.")
        return

    books = load_books()

    new_book = {
        "Title": title,
        "Author": author,
        "Year": year
    }

    books.append(new_book)

    save_books(books)

    print("✅ Book added successfully.")


def view_books():
    """
    Displays all books.
    """

    books = load_books()

    if not books:
        print("No books available.")
        return

    print("\n===== BOOK LIST =====\n")

    for index, book in enumerate(books, start=1):
        print(f"{index}. {book}")


def delete_book():
    """
    Deletes a book by title.
    """

    title = input("Enter book title to delete: ")

    books = load_books()

    updated_books = [
        book for book in books
        if book["Title"].lower() != title.lower()
    ]

    save_books(updated_books)

    print("✅ Book deleted successfully.")


def main():

    while True:

        print("\n===== LIBRARY INVENTORY SYSTEM =====")
        print("1. Add Book")
        print("2. View Books")
        print("3. Delete Book")
        print("4. Exit")

        choice = input("\nEnter choice: ")

        if choice == "1":
            add_book()

        elif choice == "2":
            view_books()

        elif choice == "3":
            delete_book()

        elif choice == "4":
            print("Exiting program...")
            break

        else:
            print("❌ Invalid choice.")


if __name__ == "__main__":
    main()
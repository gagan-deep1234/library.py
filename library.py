import json
import os

# ------------------------------
# Load existing data if available
# ------------------------------

books = []

def load_data():
    global books
    if os.path.exists("books.json"):
        try:
            with open("books.json", "r") as file:
                books = json.load(file)
        except:
            books = []


def save_data():
    with open("books.json", "w") as file:
        json.dump(books, file, indent=4)


# ------------------------------
# Functions for Library System
# ------------------------------

def add_book():
    title = input("Enter book title: ")
    author = input("Enter book author: ")
    isbn = input("Enter book ISBN: ")

    book = {
        "title": title,
        "author": author,
        "isbn": isbn,
        "status": "available"
    }

    books.append(book)
    save_data()
    print("\nBook added successfully!\n")


def view_books():
    if not books:
        print("\nNo books found!\n")
        return
    
    print("\n----- All Books -----")
    for book in books:
        print(f"Title: {book['title']}, Author: {book['author']}, ISBN: {book['isbn']}, Status: {book['status']}")
    print()


def search_book():
    key = input("Enter title or ISBN to search: ")

    found = False
    for book in books:
        if book["title"] == key or book["isbn"] == key:
            print("\nBook Found:")
            print(f"Title: {book['title']}")
            print(f"Author: {book['author']}")
            print(f"ISBN: {book['isbn']}")
            print(f"Status: {book['status']}\n")
            found = True
            break
    
    if not found:
        print("\nNo matching book found!\n")


def issue_book():
    isbn = input("Enter ISBN to issue the book: ")

    for book in books:
        if book["isbn"] == isbn:
            if book["status"] == "available":
                book["status"] = "issued"
                save_data()
                print("\nBook issued successfully!\n")
            else:
                print("\nThis book is already issued!\n")
            return
    
    print("\nBook not found!\n")


def return_book():
    isbn = input("Enter ISBN to return the book: ")

    for book in books:
        if book["isbn"] == isbn:
            if book["status"] == "issued":
                book["status"] = "available"
                save_data()
                print("\nBook returned successfully!\n")
            else:
                print("\nThis book is not issued!\n")
            return
    
    print("\nBook not found!\n")


# ------------------------------
# Main Menu
# ------------------------------

def menu():
    load_data()

    while True:
        print("----- Library Menu -----")
        print("1. Add Book")
        print("2. View All Books")
        print("3. Search Book")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_book()
        elif choice == "2":
            view_books()
        elif choice == "3":
            search_book()
        elif choice == "4":
            issue_book()
        elif choice == "5":
            return_book()
        elif choice == "6":
            print("\nExiting program... Goodbye!")
            break
        else:
            print("\nInvalid choice! Try again.\n")


# Run the program
menu()
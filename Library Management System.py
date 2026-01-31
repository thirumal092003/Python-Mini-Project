# Library Management System using Python OOP

class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_issued = False

class Library:
    def __init__(self):
        self.books = []   # encapsulation

    def add_book(self, book):
        self.books.append(book)
        print("Book added successfully")

    def show_books(self):
        if not self.books:
            print("No books available")
            return

        print("\nAvailable Books:")
        for book in self.books:
            status = "Issued" if book.is_issued else "Available"
            print(f"ID: {book.book_id}, Title: {book.title}, Author: {book.author}, Status: {status}")

    def issue_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                if not book.is_issued:
                    book.is_issued = True
                    print("Book issued successfully")
                else:
                    print("Book already issued")
                return
        print("Book not found")

    def return_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                if book.is_issued:
                    book.is_issued = False
                    print("Book returned successfully")
                else:
                    print("Book was not issued")
                return
        print("Book not found")


# Menu-driven program
library = Library()

while True:
    print("\n--- Library Menu ---")
    print("1. Add Book")
    print("2. Show Books")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        book_id = int(input("Enter Book ID: "))
        title = input("Enter Title: ")
        author = input("Enter Author: ")
        book = Book(book_id, title, author)
        library.add_book(book)

    elif choice == 2:
        library.show_books()

    elif choice == 3:
        book_id = int(input("Enter Book ID to issue: "))
        library.issue_book(book_id)

    elif choice == 4:
        book_id = int(input("Enter Book ID to return: "))
        library.return_book(book_id)

    elif choice == 5:
        print("Thank you for using Library System")
        break

    else:
        print("Invalid choice")

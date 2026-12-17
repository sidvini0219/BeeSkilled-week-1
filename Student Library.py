class Library:
    def __init__(self, books):
        self.books = books.copy()
        self.borrowed_books = {}

    def display_books(self):
        if self.books:
            print("\\nAvailable books:")
            for book in self.books:
                print("-", book)
        else:
            print("No books are available.")

    def issue_book(self, book, student_name):
        if book in self.books:
            self.books.remove(book)
            self.borrowed_books[book] = student_name
            print(book, "issued to", student_name)
        else:
            print("Sorry, book is not available.")

    def return_book(self, book, student_name):
        if self.borrowed_books.get(book) == student_name:
            del self.borrowed_books[book]
            self.books.append(book)
            print(book, "returned successfully.")
        else:
            print("This book was not issued to you.")

    def display_borrowed_books(self):
        if not self.borrowed_books:
            print("No books are borrowed.")
        else:
            for book, student in self.borrowed_books.items():
                print(book, "- borrowed by", student)


class Student:
    def __init__(self, name):
        self.name = name

    def borrow_book(self, library):
        book = input("Enter book name to borrow: ").strip()
        library.issue_book(book, self.name)

    def return_book(self, library):
        book = input("Enter book name to return: ").strip()
        library.return_book(book, self.name)


def main():
    library = Library([
        "Python Basics",
        "C Programming",
        "Data Structures",
        "Operating Systems",
        "Computer Networks"
    ])

    student = Student(input("Enter your name: ").strip())

    while True:
        print("\\n===== STUDENT LIBRARY MENU =====")
        print("1. Display available books")
        print("2. Borrow a book")
        print("3. Return a book")
        print("4. Display borrowed books")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            library.display_books()
        elif choice == "2":
            student.borrow_book(library)
        elif choice == "3":
            student.return_book(library)
        elif choice == "4":
            library.display_borrowed_books()
        elif choice == "5":
            print("Thank you for using the Student Library.")
            break
        else:
            print("Invalid choice. Select 1 to 5.")


if __name__ == "__main__":
    main()

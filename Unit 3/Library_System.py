
# Name: Divya Prakash
# Roll No: __RU-25-10479________
# Unit: 3
# Question: 3.3

from datetime import date, timedelta

class Book:
    def __init__(self, isbn, title, author):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.available = True

    @staticmethod
    def validate_isbn(isbn):
        return isbn.isdigit() and len(isbn) in (10, 13)


class Member:
    def __init__(self, name):
        self.name = name
        self.borrowed = []
        self.fine = 0


class Library:
    loan_days = 7

    def __init__(self):
        self.books = []
        self.members = []
        self.transactions = []

    @classmethod
    def set_loan_days(cls, days):
        cls.loan_days = days

    def add_book(self, book):
        self.books.append(book)
        print("Book added successfully.")

    def add_member(self, member):
        self.members.append(member)

    def issue_book(self, member, book):
        if book not in self.books:
            print("Book not found.")
        elif not book.available:
            print("Book is unavailable.")
        elif len(member.borrowed) >= 3:
            print("Borrowing limit reached.")
        else:
            book.available = False
            due_date = date.today() + timedelta(days=self.loan_days)
            member.borrowed.append((book, due_date))
            self.transactions.append("Issued: " + book.title)
            print("Book issued. Due date:", due_date)

    def return_book(self, member, book):
        for item in member.borrowed:
            if item[0] == book:
                due_date = item[1]
                days_late = max(0, (date.today() - due_date).days)
                fine = days_late * 5

                member.fine += fine
                member.borrowed.remove(item)
                book.available = True

                self.transactions.append("Returned: " + book.title)
                print("Book returned.")
                print("Late fine:", fine)
                return

        print("This book was not borrowed by this member.")

    def search_book(self, keyword):
        for book in self.books:
            if keyword.lower() in book.title.lower() or keyword.lower() in book.author.lower():
                print(book.title, "-", book.author,
                      "- Available" if book.available else "- Issued")


library = Library()

while True:
    print("\n===== LIBRARY MENU =====")
    print("1. Add Book")
    print("2. Register Member")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Search Book")
    print("6. Set Loan Days")
    print("7. Show Transactions")
    print("8. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        isbn = input("Enter ISBN: ")

        if Book.validate_isbn(isbn):
            title = input("Enter title: ")
            author = input("Enter author: ")
            library.add_book(Book(isbn, title, author))
        else:
            print("Invalid ISBN.")

    elif ch == 2:
        name = input("Enter member name: ")
        member = Member(name)
        library.add_member(member)
        print("Member ID:", len(library.members) - 1)

    elif ch == 3:
        mid = int(input("Enter member ID: "))
        title = input("Enter book title: ")

        if 0 <= mid < len(library.members):
            book = next((b for b in library.books
                         if b.title.lower() == title.lower()), None)
            if book:
                library.issue_book(library.members[mid], book)
            else:
                print("Book not found.")
        else:
            print("Invalid member ID.")

    elif ch == 4:
        mid = int(input("Enter member ID: "))
        title = input("Enter book title: ")

        if 0 <= mid < len(library.members):
            book = next((b for b in library.books
                         if b.title.lower() == title.lower()), None)
            if book:
                library.return_book(library.members[mid], book)
            else:
                print("Book not found.")
        else:
            print("Invalid member ID.")

    elif ch == 5:
        keyword = input("Enter title or author: ")
        library.search_book(keyword)

    elif ch == 6:
        days = int(input("Enter loan days: "))
        if days > 0:
            Library.set_loan_days(days)
            print("Loan period updated.")
        else:
            print("Days must be positive.")

    elif ch == 7:
        print(library.transactions)

    elif ch == 8:
        break

    else:
        print("Invalid choice.")

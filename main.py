from database.db import create_tables
from services.library_service import book, member, transaction

create_tables()

while True:
    print("""
1. Add Book
2. View Books
3. Add Member
4. View Members
5. Issue Book
6. Return Book
7. Exit
""")

    choice = input("Enter choice: ")

    if choice == "1":
        book.add_book(
            input("Title: "),
            input("Author: "),
            int(input("Quantity: "))
        )
        print("Book Added Successfully")

    elif choice == "2":
        for b in book.view_books():
            print(b)

    elif choice == "3":
        member.add_member(
            input("Name: "),
            input("Email: ")
        )
        print("Member Added")

    elif choice == "4":
        for m in member.view_members():
            print(m)

    elif choice == "5":
        transaction.issue_book(
            int(input("Book ID: ")),
            int(input("Member ID: "))
        )
        print("Book Issued")

    elif choice == "6":
        transaction.return_book(int(input("Book ID: ")))
        print("Book Returned")

    elif choice == "7":
        break

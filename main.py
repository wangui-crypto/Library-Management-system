from book import Book
from user import User
from library import Library
from transaction import transaction

library = Library()
user = User("Faith")
transaction = transaction()

if True: 
    print("1.Add book")
    print("2.View books")
    print("3.Borrow book")
    print("4.Return book")
    print("5.Exit")

try:
    choice = int(input("Enter choice: "))
except ValueError:
    print("Invalid input!")
    

if choice == 1:
    title = input("Enter book title: ")
    author = input("Enter author: ")
    book = Book(title, author)
    library.add_book(book)

elif choice == 2:
    library.display_books()

elif choice == 3:
    title = input("Enter book title to borrow: ")
    book = library.search_book(title)
    if book:
        user.borrow_book(book)
        transaction.record("Borrowed", title, user.name)
    else:
        print("Book not found.")

elif choice == 4:
    title = input("Enter book title to return: ")
    book = library.search_book(title)
    if book:
        user.return_book(book)
        transaction.record("Returned", title, user.name)
    else:
        print("Book not found")

elif choice == 5:
    transaction.save_to_file()
    print("Goodbye!")
    

else:
    print("Invalid choice.")

class User:
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []

    def borrow_book(self, book):
        if book.available:
            self.borrowed_books.append(book)
            book.borrow()
        else:
            print("Book not available.")

    def return_book(self, book):
        if book in self.borrowed_books:
            self.borrowed_books.remove(book)
            book.return_book()
        else:
            print("you did not borrow this Book.")

    def view_books(self):
        for book in self.borrowed_books:
            print(book.title)

    def get_details(self):
        print("User: {self.name}")

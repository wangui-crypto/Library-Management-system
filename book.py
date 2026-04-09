class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True

    def display_info(self):
        print("Title: {self.title}, Author: {self.author}, Available: {self.available}")

    def borrow(self):
        if self.available:
            self.available: False
            print("Book borrowed successfully.")
        else:
            print("Book is not available.")

    def return_book(self):
        self.available = True
        print("Book returned successfully.")

    def update_book(self, new_title, new_author):
        self.title = new_title
        self.author = new_author
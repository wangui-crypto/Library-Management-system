class Book:
    def __init__(self, title, author, available=True):
        self.title = title
        self.author = author
        self.available = available

    def display_info(self):
        status = "Available" if self.available else "Checked Out"
        print(f"Title: {self.title} | Author: {self.author} | Status: {status}")

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(f"Book added: {book.title}")

    def remove_book(self, title):
        for book in self.books:
            if book.title == title:
                self.books.remove(book)
                print("Book removed.")
                return
        print("Book not found.")

    def display_books(self):
        if not self.books:
            print("The library is empty.")
        for book in self.books:
            book.display_info()

    def search_book(self, title):
        for book in self.books:
            if book.title == title:
                return book
        return None
    
    def save_books(self):
        with open("books.txt", "w") as file:
            for book in self.books:
                # Fixed the logic to use dynamic data and commas for readability
                file.write(f"{book.title}, {book.author}, {book.available}\n")

# --- Execution ---
my_library = Library()

# Adding three books
book1 = Book("The Hobbit", "J.R.R. Tolkien")
book2 = Book("1984", "George Orwell")
book3 = Book("Brave New World", "Aldous Huxley")

my_library.add_book(book1)
my_library.add_book(book2)
my_library.add_book(book3)

print("\n--- Current Library Collection ---")
my_library.display_books()
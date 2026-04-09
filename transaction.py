class transaction:
    def __init__(self):
        self.history = []

    def record(self, action, book_title, username):
        entry = "{action} - {book_title} by [username]"
        self.history.append(entry)

    def show_history(self):
        for record in self.history:
            print(record)

    def save_to_file(self):
        with open("transactions.txt", "w") as file:
            for record in self.history:
                file.write(record + "\n")

    def load_from_file(self):
        try:
            with open("transactions.txt", "r") as file:
                self.history = file.readlines()
        except FileNotFoundError:
            print("No previous transactions found.")
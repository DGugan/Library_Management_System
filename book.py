class Book:
    def __init__(self, book_id, title, author, published_year):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.published_year = published_year
        self.status = "Available"

    def display_info(self):
        print(f"""
Book ID : {self.book_id}
Title   : {self.title}
Author  : {self.author}
Year    : {self.published_year}
Status  : {self.status}
""")

    def borrow(self):
        if self.status == "Available":
            self.status = "Borrowed"
            print("Book borrowed successfully.")
        else:
            print("Book already borrowed.")

    def return_book(self):
        if self.status == "Borrowed":
            self.status = "Available"
            print("Book returned successfully.")
        else:
            print("Book is already available.")

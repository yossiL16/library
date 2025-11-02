

class Book:

    def __init__(self, title:str, author:str, isbn:str):

        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_available = True

    def get_details(self):
        return f"the name of the book: {self.title}, Author's name {self.author}, ID: {self.isbn}, The book is available: {self.is_available}."

    
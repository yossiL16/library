from book import *
from user import *


class Library:

    nax_borrow_days = 14

    def __init__(self):
        self.books = {}
        self.users = {}

    def register_user(self,user: User):
        self.users[user.user_id] = user

    def add_book(self,book):
        self.books[book.isbn] = book

    def perform_borrow(self, user_id: str, isbn: str) -> None:

        if user_id in self.users and isbn in self.books:
            if self.books[isbn].is_available:
                self.users[user_id].borrow_book(self.books[isbn])
                self.books[isbn].is_available = False












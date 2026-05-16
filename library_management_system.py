class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(f"Book '{book.title}' by {book.author} with ISBN {book.isbn} added to the library.")

    def remove_book(self, title):
        for book in self.books:
            if book.title == title:
                self.books.remove(book)
                print(f"Book '{book.title}' by {book.author} with ISBN {book.isbn} removed from the library.")
                return

        print(f"Book with title '{title}' not found in the library.")

    def book_name(self, title):
        for book in self.books:
            if book.title == title:
                print(f"Book '{book.title}' by {book.author} with ISBN {book.isbn} found in the library.")
                return

        print(f"Book with title '{title}' not found in the library.")

    def display_all_books_in_library(self):
        if not self.books:
            print("No books in the library.")
        else:
            print("Books in the library:")
            for book in self.books:
                print(f"Title: {book.title}, Author: {book.author}, ISBN: {book.isbn}")


library = Library()

book1 = Book("Who Will Cry When You Die", "John", 1)
book2 = Book("Jai Hind", "Vamsi", 2)

library.add_book(book1)
library.add_book(book2)

library.display_all_books_in_library()

library.remove_book("Jai Hind")

library.book_name("Jai Hind")
library.display_all_books_in_library()

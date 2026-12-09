class Book:
    def __init__(self, title: str, author: str) -> None:
        self.title = title
        self.author = author


class Library:
    def __init__(self, name: str) -> None:
        self.name = name
        self.books = []

    def add_book(self, book: Book) -> None:
        self.books.append(book)

    def remove_book(self, book: Book) -> None:
        new_book_list: list[Book] = []

        for b in self.books:
            if b.title != book.title or b.author != book.author:
                new_book_list.append(b)

        self.books = new_book_list
                

    def search_books(self, search_string: str) -> list[Book]:

        found_book_list = []

        for book in self.books:
            if search_string.casefold() in book.title.casefold() or search_string.casefold() in book.author.casefold():
                found_book_list.append(book)

        return found_book_list

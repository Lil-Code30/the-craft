# Classes Practice

Wizards are having a hard time keeping track of all the books in their library. They need your help to create a library system that will allow them to add, remove, and search for books.

Magical incantations to find books have unfortunately not been invented yet.

## Assignment

You've been tasked with writing the code for the wizard library. Complete the `Library` and `Book` classes listed below.

Complete the `Book` class:

- Complete the `__init__(self, title: str, author: str) -> None` method.
- Set `.title` and `.author` to the values of the parameters.

Complete the `Library` class:

- Complete the `__init__(self, name: str) -> None` method.
- Initialize a `.name` member variable to the value of the `name` parameter.
- Create a `.books` member initialized to an empty list.
- Complete the `add_book(self, book: Book) -> None` method:
  - Add `book`, the given `Book` instance, to the library's `books` instance variable by appending it to the end of the list.
- Complete the `remove_book(self, book: Book) -> None` method:
  - Create a new, empty list to hold the books you want to keep.
  - Loop through every book in the library's `books` list.
  - If the book's title and author both match the one you want to remove, don't add it to the list. Otherwise, add it.
  - After checking all the books, replace the library's `books` list with the new list.

> When removing items, it is safer to create a new list of what you want to keep. Deleting items directly during a loop shifts the indices of the remaining items, causing the loop to skip data.

- Complete the `search_books(self, search_string: str) -> list[Book]` method:
  - For every book in the library check if the `search_string` is contained in the `title` or `author` field (case-insensitive).
  - Return a list of all books that match the search string, ordered in the same order as they were added to the library.

from collections.abc import Iterator, Iterable

# Итератор для коллекции книг
class BookIterator(Iterator):
    def __init__(self, books):
        self._books = books
        self._index = 0

    def __next__(self):
        try:
            book = self._books[self._index]
            self._index += 1
            return book
        except IndexError:
            raise StopIteration()
# Коллекция книг
class BookCollection(Iterable):
    def __init__(self):
        self._books = []

    def add_book(self, book):
        self._books.append(book)

    def __iter__(self):
        return BookIterator(self._books)

    def get_books_by_author(self, author):
        return [book for book in self._books if book.author == author]

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"'{self.title}' - {self.author}"


def test_iterator():
    print("\n3. Итератор (Iterator)")

    collection = BookCollection()
    collection.add_book(Book("Война и мир", "Лев Толстой"))
    collection.add_book(Book("Преступление и наказание", "Федор Достоевский"))
    collection.add_book(Book("Анна Каренина", "Лев Толстой"))
    collection.add_book(Book("Идиот", "Федор Достоевский"))

    print("Все книги в коллекции:")
    for book in collection:
        print(f"  - {book}")

    print("\nКниги Толстого:")
    for book in collection.get_books_by_author("Лев Толстой"):
        print(f"  - {book}")
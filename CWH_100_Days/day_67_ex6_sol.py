class Library:
    def __init__(self):
        self.books = ["Atomic Habits", "The Alchemist", "Rich Dad Poor Dad", "Ikigai", "The Psychology of Money"]
        self.no_of_books = len(self.books)

    def display_books(self):
        for book_no, book in enumerate(self.books, start=1):
            print(f"{book_no}. {book}")

    def add_book(self, add_this_book):
        self.books.append(add_this_book)
        self.no_of_books = len(self.books)

    def get_number_of_books(self):
        return self.no_of_books


library1 = Library()
library2 = Library()
library3 = Library()

# Add books to library1
library1.add_book("Deep Work")
library1.add_book("The 5 AM Club")

# Add books to library2
library2.add_book("Clean Code")

# Add books to library3
library3.add_book("The Pragmatic Programmer")
library3.add_book("Zero to One")
library3.add_book("Think and Grow Rich")


print("\n========== LIBRARY 1 ==========")
library1.display_books()
print("Total books:", library1.get_number_of_books())

print("\n========== LIBRARY 2 ==========")
library2.display_books()
print("Total books:", library2.get_number_of_books())

print("\n========== LIBRARY 3 ==========")
library3.display_books()
print("Total books:", library3.get_number_of_books())
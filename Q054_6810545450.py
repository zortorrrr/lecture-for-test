# Name: Kasithat Panya
# Student ID: 6810545450

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author


class Library:
    def __init__(self):
        self.__books = []
    
    def add_book(self, title, author):
        self.__books.append(Book(title, author))

    def get_book_count(self):
        return len(self.__books)
    
    def display_books(self):
        result = []
        for b in self.__books:
            result.append(f"{b.title} by {b.author}")
        return result
    

lib = Library()
while True:
    com = input("Command (add/view/count/exit): ").lower()
    if com == "exit":
        print("Goodbye.")
        break
    elif com == "add":
        title = input("Enter title: ")
        author = input("Enter author: ")
        lib.add_book(title, author)
        print("Book added.")
    elif com == "view":
        print("--- Library Holdings ---")
        for i in lib.display_books():
            print (i)
        print("------------------------")
    elif com == "count":
        print(f"Book count: {lib.get_book_count()}")
    

        
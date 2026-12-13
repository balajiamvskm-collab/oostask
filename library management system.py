class Library:
    def __init__(self, book_name, author, available_copies):
        self.__book_name = book_name
        self.__author = author
        self.__available_copies = available_copies

    def borrow_book(self):
        if self.__available_copies > 0:
            self.__available_copies -= 1
            print("You borrowed", self.__book_name)
        else:
            print("Sorry,", self.__book_name, "is not available.")

    def return_book(self):
        self.__available_copies += 1
        print("You returned", self.__book_name)

    def get_available_copies(self):
        return self.__available_copies

book_name = input("Enter the book name: ")
author = input("Enter the author name: ")

obj = Library(book_name, author, 3)

choice = input("Enter the method (borrow/return): ").lower()

if choice == "borrow":
    obj.borrow_book()
elif choice == "return":
    obj.return_book()
else:
    print("Invalid method.")

print("Available copies:", obj.get_available_copies())

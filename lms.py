class Book:
    def __init__(self, title, pages, author):
        self.title = title
        self.pages = pages
        self.author = author


class EBook(Book):
    def __init__(self, title, pages, author, filesize):
        super().__init__(title, pages, author)
        self.filesize = filesize


class LMS:
    books = []
    def save_to_file(self):
        try:
            with open("books.txt", "w") as file:
                for b in self.books:
                    if isinstance(b, EBook):
                        file.write(f"{b.title}|{b.pages}|{b.author}|{b.filesize}\n")
                    else:
                        file.write(f"{b.title}|{b.pages}|{b.author}\n")
        except Exception as e:
            print("Error:", e)

  
    def load_from_file(self):
        try:
            with open("books.txt", "r") as file:
                for line in file:
                    parts = line.strip().split("|")

                    if len(parts) == 3:
                        title, pages, author = parts
                        self.books.append(Book(title, pages, author))

                    elif len(parts) == 4:
                        title, pages, author, size = parts
                        self.books.append(EBook(title, pages, author, size))

        except FileNotFoundError:
            print("books.txt not found, starting empty...")

        except Exception as e:
            print("Error loading:", e)

    
    def add_book(self):
        print("\n1. Physical Book")
        print("2. EBook")
        choice = input("Enter your choice: ")

        title = input("Enter title: ")
        pages = input("Enter pages: ")
        author = input("Enter author: ")

        if choice == "1":
            book = Book(title, pages, author)

        elif choice == "2":
            filesize = input("Enter filesize: ")
            book = EBook(title, pages, author, filesize)

        else:
            print("Invalid choice.")
            return

        self.books.append(book)
        self.save_to_file()
        print("Book added successfully.")

    
    def remove_book(self):
        name = input("Enter book title to remove: ")
        removed = False

        for b in self.books:
            if b.title == name:
                self.books.remove(b)
                removed = True
                break

        if removed:
            print("Book removed.")
            self.save_to_file()
        else:
            print("Book not found.")

    
    def search_book(self):
        name = input("Enter book name: ")

        for b in self.books:
            if b.title == name:
                print("\nBook found")
                print("Title:", b.title)
                print("Pages:", b.pages)
                print("Author:", b.author)
                if isinstance(b, EBook):
                    print("Filesize:", b.filesize)
                return

        print("Book not found.")

    
    def display(self):
        if not self.books:
            print("No books available.")
            return

        for b in self.books:
            print("\n----------------")
            print("Title:", b.title)
            print("Pages:", b.pages)
            print("Author:", b.author)
            if isinstance(b, EBook):
                print("Filesize:", b.filesize)
            else:
                print("Physical Book")


lms = LMS()
lms.load_from_file()

while True:
    print("\n===== LIBRARY MENU =====")
    print("1. Add Book")
    print("2. Remove Book")
    print("3. Search Book")
    print("4. Display All Books")
    print("5. Exit")

    ch = input("Enter choice: ")

    if ch == "1":
        lms.add_book()
    elif ch == "2":
        lms.remove_book()
    elif ch == "3":
        lms.search_book()
    elif ch == "4":
        lms.display()
    elif ch == "5":
        print("Exiting...")
        break
    else:
        print("Invalid choice. Try again.")



#with dictionary
import json

# -------------------- Book Classes --------------------
class Book:
    def __init__(self, title, pages, author):
        self.title = title
        self.pages = pages
        self.author = author

    # Convert object to dictionary for JSON
    def to_dict(self):
        return {"type": "Book", "title": self.title, "pages": self.pages, "author": self.author}


class EBook(Book):
    def __init__(self, title, pages, author, filesize):
        super().__init__(title, pages, author)
        self.filesize = filesize

    # Convert object to dictionary for JSON
    def to_dict(self):
        return {"type": "EBook", "title": self.title, "pages": self.pages, "author": self.author, "filesize": self.filesize}


# -------------------- LMS Class --------------------
class LMS:
    def __init__(self):
        self.books = []

    # Save books to JSON file
    def save_to_file(self):
        try:
            data = [b.to_dict() for b in self.books]
            with open("books.json", "w") as file:
                json.dump(data, file, indent=4)
        except Exception as e:
            print("Error saving:", e)

    # Load books from JSON file
    def load_from_file(self):
        try:
            with open("books.json", "r") as file:
                data = json.load(file)
                for item in data:
                    if item["type"] == "Book":
                        self.books.append(Book(item["title"], item["pages"], item["author"]))
                    elif item["type"] == "EBook":
                        self.books.append(EBook(item["title"], item["pages"], item["author"], item["filesize"]))
        except FileNotFoundError:
            print("books.json not found, starting empty...")
        except Exception as e:
            print("Error loading:", e)

    # Add book
    def add_book(self):
        print("\n1. Physical Book")
        print("2. EBook")
        choice = input("Enter your choice: ")

        title = input("Enter title: ")
        pages = input("Enter pages: ")
        author = input("Enter author: ")

        if choice == "1":
            book = Book(title, pages, author)
        elif choice == "2":
            filesize = input("Enter filesize: ")
            book = EBook(title, pages, author, filesize)
        else:
            print("Invalid choice.")
            return

        self.books.append(book)
        self.save_to_file()
        print("Book added successfully.")

    # Remove book
    def remove_book(self):
        name = input("Enter book title to remove: ")

        for b in self.books:
            if b.title == name:
                self.books.remove(b)
                print("Book removed.")
                self.save_to_file()
                return

        print("Book not found.")

    # Search book
    def search_book(self):
        name = input("Enter book title to search: ")

        for b in self.books:
            if b.title == name:
                print("\nBook found")
                print("Title:", b.title)
                print("Pages:", b.pages)
                print("Author:", b.author)
                if isinstance(b, EBook):
                    print("Filesize:", b.filesize)
                return

        print("Book not found.")

    # Display all books
    def display(self):
        if not self.books:
            print("No books available.")
            return

        for b in self.books:
            print("\n----------------")
            print("Title:", b.title)
            print("Pages:", b.pages)
            print("Author:", b.author)
            if isinstance(b, EBook):
                print("Filesize:", b.filesize)
            else:
                print("Physical Book")


# -------------------- Main Program --------------------
lms = LMS()
lms.load_from_file()

while True:
    print("\n===== LIBRARY MENU =====")
    print("1. Add Book")
    print("2. Remove Book")
    print("3. Search Book")
    print("4. Display All Books")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        lms.add_book()
    elif choice == "2":
        lms.remove_book()
    elif choice == "3":
        lms.search_book()
    elif choice == "4":
        lms.display()
    elif choice == "5":
        print("Exiting...")
        break
    else:
        print("Invalid choice. Try again.")

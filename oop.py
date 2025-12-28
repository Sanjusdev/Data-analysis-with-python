class Book:
    def display_info(self,book,title,author):
        self.book = book
        self.title = title
        self.author = author
        print(f"The title of the book is {title} and the author is {author}")

    
D=Book()
D.display_info("book1","the alchemist","paulo coelho")
D.display_info("book2","1984","george orwell")
D.display_info("book3","to kill a mockingbird","harper lee")
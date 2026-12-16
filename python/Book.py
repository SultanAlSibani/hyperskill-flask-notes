class Book:
    #Class Attributes
    material = "paper"
    cover = "paperback"
    all_books = []

    #Constructor
    def __init__(self, name, pages):
        self.name = name
        self.pages = pages
        Book.all_books.append(self)
class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages
    def __len__(self):
        return self.pages

# Membuat objek Book
book1 = Book("Python Basics", 352)
print(len(book1))

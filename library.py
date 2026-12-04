class Library:
    def __init__(self):
        self.books = {}

    def add_book(self, title, author):
        if not title or not author:
            return "Input Missing"
        self.books[title] = author
        return "Book Added"

    def issue_book(self, title):
        if title not in self.books:
            return "Book Not Found"
        del self.books[title]
        return "Book Issued"

    def return_book(self, title, author):
        self.books[title] = author
        return "Book Returned"

    def search_book(self, title):
        if title in self.books:
            return f"Found: {title} by {self.books[title]}"
        return "Book Not Found"

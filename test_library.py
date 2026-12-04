from library import Library

def test_add_book():
    lib = Library()
    assert lib.add_book("Wings of Fire", "Kalam") == "Book Added"

def test_add_empty():
    lib = Library()
    assert lib.add_book("", "Kalam") == "Input Missing"

def test_issue_book():
    lib = Library()
    lib.add_book("Atomic Habits", "James")
    assert lib.issue_book("Atomic Habits") == "Book Issued"

def test_issue_not_found():
    lib = Library()
    assert lib.issue_book("Unknown") == "Book Not Found"

def test_return_book():
    lib = Library()
    assert lib.return_book("Wings of Fire", "Kalam") == "Book Returned"

def test_search_found():
    lib = Library()
    lib.add_book("Python", "Guido")
    assert "Found" in lib.search_book("Python")

def test_search_not_found():
    lib = Library()
    assert lib.search_book("No Book") == "Book Not Found"

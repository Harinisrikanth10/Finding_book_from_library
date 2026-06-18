books={"To Kill a Mockingbird": "101",
        "1984": "102",
        "The Alchemist": "103",
        "The Kite Runner": "104",
        "Fantasy": "105"}
def search_book(book_name):
    if book_name in books:
        return books[book_name]
    else:
        return "Book not found"
result=search_book("1984")
print(result)
from .models import Author, Genre, Book


books = Book.objects.all()

for book in books:
    print("Book:", book.title)
    print("Author:", book.author.name)

    for genre in book.genres.all():
        print("Genre:", genre.name)

    print("------------------------")



books = Book.objects.select_related(
    'author'
).prefetch_related(
    'genres'
)

for book in books:
    print("Book:", book.title)
    print("Author:", book.author.name)

    for genre in book.genres.all():
        print("Genre:", genre.name)

    print("------------------------")


author = Author.objects.get(name="J.K. Rowling")

books = author.books.all()

print("Author:", author.name)

for book in books:
    print("Book:", book.title)


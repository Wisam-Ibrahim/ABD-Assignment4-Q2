"""Populate the database with sample authors and books."""
import os
import datetime as dt
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "bookstore.settings")
django.setup()

from books.models import Author, Book

Book.objects.all().delete()
Author.objects.all().delete()

orwell = Author.objects.create(name="George Orwell", birth_date=dt.date(1903, 6, 25), country="United Kingdom")
austen = Author.objects.create(name="Jane Austen", birth_date=dt.date(1775, 12, 16), country="United Kingdom")
lee = Author.objects.create(name="Harper Lee", birth_date=dt.date(1926, 4, 28), country="United States")
tolkien = Author.objects.create(name="J.R.R. Tolkien", birth_date=dt.date(1892, 1, 3), country="United Kingdom")
marquez = Author.objects.create(name="Gabriel Garcia Marquez", birth_date=dt.date(1927, 3, 6), country="Colombia")

books = [
    ("1984", orwell, dt.date(1949, 6, 8), "9780451524935"),
    ("Animal Farm", orwell, dt.date(1945, 8, 17), "9780451526342"),
    ("Pride and Prejudice", austen, dt.date(1813, 1, 28), "9780141439518"),
    ("Emma", austen, dt.date(1815, 12, 23), "9780141439587"),
    ("Sense and Sensibility", austen, dt.date(1811, 10, 30), "9780141439662"),
    ("To Kill a Mockingbird", lee, dt.date(1960, 7, 11), "9780061120084"),
    ("The Hobbit", tolkien, dt.date(1937, 9, 21), "9780547928227"),
    ("The Fellowship of the Ring", tolkien, dt.date(1954, 7, 29), "9780547928210"),
    ("One Hundred Years of Solitude", marquez, dt.date(1967, 5, 30), "9780060883287"),
]
for title, author, d, isbn in books:
    Book.objects.create(title=title, author=author, published_date=d, isbn=isbn)

print(f"{Author.objects.count()} authors and {Book.objects.count()} books added to the database.")

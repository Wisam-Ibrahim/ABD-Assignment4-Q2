"""Query and display a list of authors and the number of books written by each."""
import os
import django
from django.db.models import Count

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "bookstore.settings")
django.setup()

from books.models import Author

authors = Author.objects.annotate(book_count=Count("books")).order_by("id")

print("=" * 55)
print("AUTHORS AND NUMBER OF BOOKS WRITTEN")
print("=" * 55)
print(f"{'ID':<4}{'Author':<28}{'Country':<16}{'Books':<6}")
print("-" * 55)
for a in authors:
    print(f"{a.id:<4}{a.name:<28}{a.country:<16}{a.book_count:<6}")
print("-" * 55)

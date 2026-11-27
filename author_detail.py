"""Query and display details of an author along with the list of books written by them.

Usage:  python author_detail.py <author_id>
"""
import os
import sys
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "bookstore.settings")
django.setup()

from books.models import Author

author_id = int(sys.argv[1]) if len(sys.argv) > 1 else 1

try:
    author = Author.objects.get(pk=author_id)
    print("=" * 62)
    print(f"AUTHOR DETAILS (ID = {author.pk})")
    print("=" * 62)
    print(f"Name       : {author.name}")
    print(f"Birth Date : {author.birth_date}")
    print(f"Country    : {author.country}")
    print("-" * 62)
    print("Books written by this author:")
    for i, book in enumerate(author.books.all(), start=1):
        print(f"  {i}. {book.title}  ({book.published_date}, ISBN: {book.isbn})")
except Author.DoesNotExist:
    print(f"No author found with ID {author_id}.")

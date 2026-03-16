from django.test import TestCase
from datetime import date
from django.core.files.uploadedfile import SimpleUploadedFile

from bookapp.models import Book, Author


class BookModelTest(TestCase):

    def test_book_creation_without_author_and_cover(self):
        book = Book.objects.create(
            title="Test Book",
            pages=100,
            rating=4,
            status="Re",
            published_date=date(2020, 1, 1)
        )

        self.assertEqual(book.title, "Test Book")
        self.assertEqual(book.pages, 100)
        self.assertEqual(book.rating, 4)

    def test_invalid_pages(self):

        book = Book(
            title="Test Book",
            pages=0,
            rating=3,
            status="Re",
            published_date=date(2020, 1, 1)
        )

        with self.assertRaises(Exception):
            book.full_clean()

    def test_invalid_rating(self):

        book = Book(
            title="Test Book",
            pages=100,
            rating=6,
            status="Re",
            published_date=date(2020, 1, 1)
        )

        with self.assertRaises(Exception):
            book.full_clean()

    def test_read_date_before_published_date(self):

        book = Book(
            title="Test Book",
            pages=100,
            rating=4,
            status="Re",
            published_date=date(2020, 1, 10),
            read_date=date(2020, 1, 1)
        )

        with self.assertRaises(Exception):
            book.full_clean()

    def test_book_with_author(self):

        author = Author.objects.create(
            name="John",
            last_name="Doe"
        )

        book = Book.objects.create(
            title="Book with Author",
            pages=120,
            status="Re",
            published_date=date(2020, 1, 1)
        )

        book.authors.add(author)

        self.assertEqual(book.authors.count(), 1)

    def test_book_with_cover(self):

        cover = SimpleUploadedFile(
            "cover.jpg",
            b"file_content",
            content_type="image/jpeg"
        )

        book = Book.objects.create(
            title="Book with Cover",
            pages=100,
            status="Re",
            published_date=date(2020, 1, 1),
            cover_image=cover
        )

        self.assertTrue(book.cover_image)



        
from django.test import TestCase
from bookapp.forms import BookForm
from django.core.files.uploadedfile import SimpleUploadedFile


class BookFormTest(TestCase):

    def test_valid_form_without_author_and_cover(self):

        form_data = {
            "title": "Valid Book",
            "pages": 200,
            "rating": 4,
            "status": "Re",
            "published_date": "2020-01-01"
        }

        form = BookForm(data=form_data)

        self.assertTrue(form.is_valid())

    def test_title_too_long(self):

        form_data = {
            "title": "A" * 51,
            "pages": 100,
            "status": "Re",
            "published_date": "2020-01-01"
        }

        form = BookForm(data=form_data)

        self.assertFalse(form.is_valid())

    def test_title_error_message(self):

        form_data = {
            "title": "A" * 51,
            "pages": 100,
            "status": "Re",
            "published_date": "2020-01-01"
        }

        form = BookForm(data=form_data)

        self.assertEqual(
            form.errors["title"][0],
            "The title must be less than 50 characters long"
        )

    def test_title_empty(self):

        form_data = {
            "title": "",
            "pages": 100,
            "status": "Re",
            "published_date": "2020-01-01"
        }

        form = BookForm(data=form_data)

        self.assertFalse(form.is_valid())

    def test_pages_invalid(self):

        form_data = {
            "title": "Test",
            "pages": 0,
            "status": "Re",
            "published_date": "2020-01-01"
        }

        form = BookForm(data=form_data)

        self.assertFalse(form.is_valid())

    def test_rating_invalid(self):

        form_data = {
            "title": "Test",
            "pages": 100,
            "rating": 6,
            "status": "Re",
            "published_date": "2020-01-01"
        }

        form = BookForm(data=form_data)

        self.assertFalse(form.is_valid())

    def test_read_date_invalid(self):

        form_data = {
            "title": "Test",
            "pages": 100,
            "status": "Re",
            "published_date": "2020-01-10",
            "read_date": "2020-01-01"
        }

        form = BookForm(data=form_data)

        self.assertFalse(form.is_valid())

    def test_read_date_error_message(self):

        form_data = {
            "title": "Test",
            "pages": 100,
            "status": "Re",
            "published_date": "2020-01-10",
            "read_date": "2020-01-01"
        }

        form = BookForm(data=form_data)

        self.assertEqual(
            form.errors["read_date"][0],
            "The read date must be after the published date"
        )

    def test_form_with_author(self):

        form_data = {
            "title": "Book with Author",
            "pages": 120,
            "status": "Re",
            "published_date": "2020-01-01"
        }

        form = BookForm(data=form_data)

        self.assertTrue(form.is_valid())

    def test_form_with_cover(self):

        form_data = {
            "title": "Book with Cover",
            "pages": 100,
            "status": "Re",
            "published_date": "2020-01-01"
        }

        file_data = {
            "cover_image": SimpleUploadedFile(
                "cover.jpg",
                b"file_content",
                content_type="image/jpeg"
            )
        }

        form = BookForm(data=form_data, files=file_data)

        self.assertTrue(form.is_valid())

        
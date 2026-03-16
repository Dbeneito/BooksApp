from django.test import TestCase, Client
from django.contrib.auth.models import User, Group, Permission
from datetime import date

from bookapp.models import Book


class BookViewsTest(TestCase):

    def setUp(self):

        self.client = Client()

        self.admin = User.objects.create_user(
            username="admin",
            password="1234"
        )

        self.user = User.objects.create_user(
            username="user",
            password="1234"
        )

        admin_group = Group.objects.create(name="Admin")

        permissions = Permission.objects.filter(content_type__model="book")

        admin_group.permissions.set(permissions)

        self.admin.groups.add(admin_group)

        self.book = Book.objects.create(
            title="Test Book",
            pages=100,
            status="Re",
            published_date=date(2020, 1, 1)
        )

    def test_list_view_accessible_to_all(self):

        response = self.client.get("/bookapp/list")

        self.assertEqual(response.status_code, 200)

    def test_detail_requires_login(self):

        response = self.client.get(f"/bookapp/{self.book.id}/detail")

        self.assertNotEqual(response.status_code, 200)

    def test_detail_authenticated(self):

        self.client.login(username="user", password="1234")

        response = self.client.get(f"/bookapp/{self.book.id}/detail")

        self.assertEqual(response.status_code, 200)

    def test_form_admin(self):

        self.client.login(username="admin", password="1234")

        response = self.client.get("/bookapp/form")

        self.assertEqual(response.status_code, 200)

    def test_form_without_permission(self):

        self.client.login(username="user", password="1234")

        response = self.client.get("/bookapp/form")

        self.assertNotEqual(response.status_code, 200)

    def test_edit_admin(self):

        self.client.login(username="admin", password="1234")

        response = self.client.get(f"/bookapp/{self.book.id}/edit")

        self.assertEqual(response.status_code, 200)

    def test_edit_without_permission(self):

        self.client.login(username="user", password="1234")

        response = self.client.get(f"/bookapp/{self.book.id}/edit")

        self.assertNotEqual(response.status_code, 200)

    def test_delete_admin(self):

        self.client.login(username="admin", password="1234")

        response = self.client.get(f"/bookapp/{self.book.id}/delete")

        self.assertEqual(response.status_code, 200)

    def test_delete_without_permission(self):

        self.client.login(username="user", password="1234")

        response = self.client.get(f"/bookapp/{self.book.id}/delete")

        self.assertNotEqual(response.status_code, 200)




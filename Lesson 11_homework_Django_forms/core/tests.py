import shutil
from pathlib import Path

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse

from .models import Film


TEST_MEDIA_ROOT = Path(__file__).resolve().parent.parent / "test_media"


@override_settings(MEDIA_ROOT=TEST_MEDIA_ROOT)
class FilmCatalogTests(TestCase):
    @classmethod
    def tearDownClass(cls):
        super().tearDownClass()
        if TEST_MEDIA_ROOT.exists():
            shutil.rmtree(TEST_MEDIA_ROOT)

    def setUp(self):
        self.film = Film.objects.create(
            title="Test Film",
            description="Test description",
            release_date="2025-05-01",
            country="Japan",
            poster=SimpleUploadedFile(
                "poster.svg",
                b"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 10 10'></svg>",
                content_type="image/svg+xml",
            ),
        )

    def test_home_page_shows_film_cards(self):
        response = self.client.get(reverse("homePage"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Сайт про фільми")
        self.assertContains(response, "Test Film")
        self.assertContains(response, "Japan")

    def test_add_film_page_loads_form(self):
        response = self.client.get(reverse("addFilmPage"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Форма для створення фільму")
        self.assertContains(response, "Назва фільму")
        self.assertContains(response, "Опис фільму")

    def test_post_creates_new_film_and_redirects_to_details(self):
        response = self.client.post(
            reverse("addFilmPage"),
            data={
                "title": "New Movie",
                "description": "New description",
                "release_date": "2025-06-05",
                "country": "USA",
                "poster": SimpleUploadedFile(
                    "new-poster.svg",
                    b"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 10 10'></svg>",
                    content_type="image/svg+xml",
                ),
            },
        )

        created_film = Film.objects.get(title="New Movie")
        self.assertRedirects(response, reverse("filmDetailPage", args=[created_film.slug]))

    def test_detail_page_shows_full_information(self):
        response = self.client.get(reverse("filmDetailPage", args=[self.film.slug]))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Film")
        self.assertContains(response, "Test description")
        self.assertContains(response, "Japan")

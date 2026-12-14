from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from .models import CarMake, CarModel

class BestCarsPagesTests(TestCase):
    def setUp(self):
        make = CarMake.objects.create(name="Toyota")
        CarModel.objects.create(name="Camry", make=make, year=2024)

    def test_homepage_shows_demo_dealers(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Best Cars of Kansas City")

    def test_dealers_by_state_api(self):
        response = self.client.get(reverse("get_dealers_by_state", args=["Kansas"]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Kansas City")

    def test_car_makes_endpoint(self):
        response = self.client.get(reverse("get_cars"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Toyota")

    def test_register_page_has_five_fields(self):
        response = self.client.get(reverse("register"))
        self.assertEqual(response.status_code, 200)
        for field in ("username", "first_name", "last_name", "email", "password"):
            self.assertContains(response, f'name="{field}"')

    def test_login_logout_flow(self):
        User.objects.create_user(username="demo", password="DemoPass123!")
        self.client.login(username="demo", password="DemoPass123!")
        self.assertTrue(self.client.get(reverse("home")).wsgi_request.user.is_authenticated)
        self.client.get(reverse("logout"))
        self.assertFalse(self.client.get(reverse("home")).wsgi_request.user.is_authenticated)

from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from restaurant.models import Booking, Menu
from restaurant.serializers import MenuSerializer


class MenuViewTest(APITestCase):
    def setUp(self):
        Menu.objects.create(title="Greek Salad", price="12.50", inventory=10)
        Menu.objects.create(title="Bruschetta", price="7.00", inventory=20)

    def test_get_all(self):
        response = self.client.get(reverse("menu-list"))
        expected = MenuSerializer(Menu.objects.order_by("id"), many=True).data
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, expected)

    def test_anonymous_cannot_create(self):
        response = self.client.post(reverse("menu-list"), {"title": "Pasta", "price": "9.00", "inventory": 5})
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)


class BookingViewTest(APITestCase):
    url = "/restaurant/booking/tables/"

    def test_requires_authentication(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_authenticated_user_can_book(self):
        self.client.force_authenticate(User.objects.create_user(username="guest"))
        data = {"name": "Anna", "no_of_guests": 2, "booking_date": "2027-01-15T19:00:00Z"}
        response = self.client.post(self.url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Booking.objects.count(), 1)


class IndexViewTest(APITestCase):
    def test_home_page(self):
        response = self.client.get(reverse("home"))
        self.assertTemplateUsed(response, "index.html")

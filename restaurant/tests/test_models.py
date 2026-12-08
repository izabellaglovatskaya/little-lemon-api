from decimal import Decimal

from django.test import TestCase

from restaurant.models import Menu


class MenuModelTest(TestCase):
    def test_string_representation(self):
        item = Menu.objects.create(title="IceCream", price=Decimal("80.00"), inventory=100)
        self.assertEqual(str(item), "IceCream : 80.00")

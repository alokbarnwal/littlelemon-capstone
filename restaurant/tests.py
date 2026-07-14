from django.utils import timezone
from rest_framework.test import APITestCase
from rest_framework import status
from .models import MenuItem, Booking


class MenuItemModelTest(APITestCase):
    def test_create_menu_item(self):
        item = MenuItem.objects.create(title='Bruschetta', price=5.99, inventory=20)
        self.assertEqual(item.title, 'Bruschetta')
        self.assertEqual(float(item.price), 5.99)
        self.assertEqual(item.inventory, 20)
        self.assertEqual(str(item), 'Bruschetta')


class BookingModelTest(APITestCase):
    def test_create_booking(self):
        dt = timezone.now()
        booking = Booking.objects.create(name='Alice', no_of_guests=4, booking_date=dt)
        self.assertEqual(booking.name, 'Alice')
        self.assertEqual(booking.no_of_guests, 4)
        self.assertEqual(booking.booking_date, dt)


class MenuItemAPITest(APITestCase):
    def test_get_menu_items_unauthenticated(self):
        response = self.client.get('/api/menu-items/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)


class BookingAPITest(APITestCase):
    def test_post_booking_unauthenticated_rejected(self):
        data = {'name': 'Bob', 'no_of_guests': 2, 'booking_date': '2026-08-01T19:00:00Z'}
        response = self.client.post('/api/bookings/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

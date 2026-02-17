from django.test import TestCase
from django.urls import reverse

class BasicTest(TestCase):

    def test_homepage_status(self):
        response = self.client.get("/")
        self.assertIn(response.status_code, [200, 404])

    def test_example(self):
        self.assertEqual(1 + 1, 2)

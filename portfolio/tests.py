from django.test import Client, TestCase
from django.urls import reverse

from .models import ContactMessage


class PortfolioTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_home_page_renders_required_sections(self):
        response = self.client.get(reverse('portfolio:home'))
        self.assertEqual(response.status_code, 200)
        html = response.content.decode('utf-8')
        self.assertIn('Rosevelt', html)
        self.assertIn('Palawan State University', html)
        self.assertIn('images/profile.jpg', html)
        self.assertIn('Figma', html)
        self.assertIn('Adobe Photoshop', html)
        self.assertIn('Django 5', html)
        self.assertIn('Beyond the Screen', html)

    def test_contact_form_ajax_submission_saves_to_sqlite(self):
        response = self.client.post(
            reverse('portfolio:contact_submit'),
            data={
                'name': 'Jane Doe',
                'email': 'jane@example.com',
                'subject': 'UI Design Inquiry',
                'message': 'Hello Rosevelt, I would love to collaborate on a web project.',
            },
            HTTP_X_REQUESTED_WITH='XMLHttpRequest',
        )
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertTrue(data['ok'])
        self.assertEqual(ContactMessage.objects.count(), 1)
        msg = ContactMessage.objects.first()
        self.assertEqual(msg.name, 'Jane Doe')
        self.assertEqual(msg.email, 'jane@example.com')

    def test_contact_form_invalid_submission_returns_400(self):
        response = self.client.post(
            reverse('portfolio:contact_submit'),
            data={
                'name': 'A',
                'email': 'not-an-email',
                'message': 'short',
            },
            HTTP_X_REQUESTED_WITH='XMLHttpRequest',
        )
        self.assertEqual(response.status_code, 400)
        data = response.json()
        self.assertFalse(data['ok'])
        self.assertIn('name', data['errors'])
        self.assertIn('email', data['errors'])
        self.assertIn('message', data['errors'])
        self.assertEqual(ContactMessage.objects.count(), 0)

    def test_contact_form_standard_post_redirects(self):
        response = self.client.post(
            reverse('portfolio:contact_submit'),
            data={
                'name': 'Mark Santos',
                'email': 'mark@example.com',
                'subject': 'Hello',
                'message': 'Testing standard non-JS form submission on Django.',
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(ContactMessage.objects.count(), 1)

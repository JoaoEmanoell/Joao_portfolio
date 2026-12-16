from io import StringIO
from unittest.mock import patch

import requests
from django.test import TestCase, Client, override_settings
from django.core.management import call_command
from django.contrib import admin
from django.contrib.auth import get_user_model

from .models import Profile, Item, Contact
from .services import send_contact_email


@override_settings(BREVO_API_KEY='')
class PortfolioTests(TestCase):

    def test_home(self):
        self.assertContains(self.client.get('/'), 'João')

    def test_visibility(self):
        Item.objects.create(
            kind='project',
            title='Projeto secreto',
            visible=False,
        )
        self.assertNotContains(
            self.client.get('/'),
            'Projeto secreto',
        )

    def test_contact(self):
        response = self.client.post(
            '/',
            {
                'name': 'Teste',
                'email': 'teste@example.com',
                'message': 'Olá',
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Contact.objects.count(), 1)

    def test_invalid_contact(self):
        self.client.post(
            '/',
            {
                'name': 'Teste',
                'email': 'inválido',
                'message': 'Olá',
            },
        )
        self.assertFalse(Contact.objects.exists())

    def test_honeypot(self):
        self.client.post(
            '/',
            {
                'name': 'Teste',
                'email': 'teste@example.com',
                'message': 'Olá',
                'website': 'spam',
            },
        )
        self.assertFalse(Contact.objects.exists())

    def test_csrf(self):
        self.assertEqual(
            Client(enforce_csrf_checks=True).post('/').status_code,
            403,
        )

    def test_rate_limit(self):
        data = {
            'name': 'Teste',
            'email': 'teste@example.com',
            'message': 'Olá',
        }

        self.client.post('/', data)
        self.client.post('/', data)

        self.assertEqual(Contact.objects.count(), 1)


class ModelTests(TestCase):

    def test_profile_str(self):
        profile = Profile.objects.create(
            name='João Emanoel',
            bio='Desenvolvedor Python',
        )
        self.assertEqual(str(profile), 'João Emanoel')

    def test_item_str(self):
        item = Item.objects.create(
            kind='project',
            title='SGE',
        )
        self.assertEqual(str(item), 'SGE')

    def test_item_ordering(self):
        Item.objects.create(
            kind='skill',
            title='Django',
            order=2,
        )
        Item.objects.create(
            kind='skill',
            title='Python',
            order=1,
        )

        titles = list(
            Item.objects.values_list('title', flat=True)
        )

        self.assertEqual(titles, ['Python', 'Django'])


class SeedPortfolioTests(TestCase):

    def test_seed_creates_content(self):
        output = StringIO()

        call_command('seed_portfolio', stdout=output)

        self.assertEqual(Profile.objects.count(), 1)
        self.assertEqual(
            Item.objects.filter(kind='skill').count(),
            10,
        )
        self.assertEqual(
            Item.objects.filter(kind='project').count(),
            2,
        )
        self.assertIn(
            'Conteúdo inicial preparado.',
            output.getvalue(),
        )

    def test_seed_does_not_duplicate(self):
        output = StringIO()

        call_command('seed_portfolio', stdout=output)
        call_command('seed_portfolio', stdout=output)

        self.assertEqual(Profile.objects.count(), 1)
        self.assertEqual(Item.objects.count(), 12)

    def test_seed_preserves_existing_content(self):
        Profile.objects.create(
            name='João Emanoel',
            bio='Biografia personalizada',
        )

        Item.objects.create(
            kind='project',
            title='SGE',
            description='Descrição personalizada',
        )

        call_command('seed_portfolio', stdout=StringIO())

        profile = Profile.objects.first()
        project = Item.objects.get(
            kind='project',
            title='SGE',
        )

        self.assertEqual(
            profile.bio,
            'Biografia personalizada',
        )
        self.assertEqual(
            project.description,
            'Descrição personalizada',
        )


class AdminTests(TestCase):

    def test_contact_add_permission(self):
        user = get_user_model().objects.create_superuser(
            username='admin_test',
            password='test-password-123',
        )

        self.client.force_login(user)

        response = self.client.get(
            '/admin/core/contact/add/',
        )

        self.assertEqual(response.status_code, 403)
        self.assertIn(Contact, admin.site._registry)


@override_settings(
    BREVO_API_KEY='test-api-key',
    BREVO_SENDER_NAME='JoaoDev',
    BREVO_SENDER_EMAIL='sender@example.com',
    CONTACT_RECIPIENT_EMAIL='recipient@example.com',
)
class ContactEmailTests(TestCase):

    def setUp(self):
        self.contact = Contact.objects.create(
            name='Teste',
            email='teste@example.com',
            message='Mensagem de teste',
        )

    @patch('core.services.requests.post')
    def test_email_success(self, mock_post):
        mock_post.return_value.status_code = 201

        result = send_contact_email(self.contact)

        self.assertTrue(result)
        mock_post.assert_called_once()

        payload = mock_post.call_args.kwargs['json']

        self.assertEqual(
            payload['replyTo']['email'],
            self.contact.email,
        )
        self.assertEqual(
            payload['to'][0]['email'],
            'recipient@example.com',
        )

    @patch('core.services.requests.post')
    def test_email_connection_failure(self, mock_post):
        mock_post.side_effect = requests.ConnectionError()

        self.assertFalse(
            send_contact_email(self.contact)
        )

    @patch('core.services.requests.post')
    def test_email_http_failure(self, mock_post):
        mock_post.return_value.raise_for_status.side_effect = (
            requests.HTTPError()
        )

        self.assertFalse(
            send_contact_email(self.contact)
        )

    @override_settings(BREVO_API_KEY='')
    @patch('core.services.requests.post')
    def test_email_missing_configuration(self, mock_post):
        self.assertFalse(
            send_contact_email(self.contact)
        )

        mock_post.assert_not_called()

    @patch('core.views.send_contact_email')
    def test_contact_triggers_email(self, mock_send):
        mock_send.return_value = True

        response = self.client.post(
            '/',
            {
                'name': 'Visitante',
                'email': 'visitante@example.com',
                'message': 'Nova oportunidade',
            },
        )

        self.assertEqual(response.status_code, 302)

        contact = Contact.objects.get(
            email='visitante@example.com',
        )

        mock_send.assert_called_once_with(contact)

    @patch('core.views.send_contact_email')
    def test_contact_saved_when_email_fails(self, mock_send):
        mock_send.return_value = False

        response = self.client.post(
            '/',
            {
                'name': 'Visitante',
                'email': 'visitante@example.com',
                'message': 'Mensagem importante',
            },
        )

        self.assertEqual(response.status_code, 302)

        self.assertTrue(
            Contact.objects.filter(
                email='visitante@example.com',
            ).exists()
        )

        mock_send.assert_called_once()

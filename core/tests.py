from django.test import TestCase, Client
from django.core.management import call_command
from django.contrib import admin
from django.contrib.auth import get_user_model
from io import StringIO

from .models import Profile, Item, Contact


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

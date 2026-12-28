from django.core.management.base import BaseCommand
from core.models import Profile, Item


class Command(BaseCommand):
    help = 'Cria conteúdo inicial sem sobrescrever alterações.'

    def handle(self, *args, **kwargs):
        if not Profile.objects.exists():
            Profile.objects.create(
                bio=(
                    'Desenvolvo aplicações web com Python, Django '
                    'e bancos de dados. Busco transformar regras '
                    'de negócio em soluções úteis, organizadas '
                    'e confiáveis.'
                ),
                github='https://github.com/JoaoEmanoell',
            )

        skills = [
            'Python',
            'Django',
            'SQL',
            'SQLite',
            'PostgreSQL',
            'Docker',
            'Git',
            'GitHub Actions',
            'HTML',
            'CSS',
            'JavaScript',
            'Django REST Framework',
            'JWT',
            'GroqCloud',
            'Render',
            'Neon',
            'Webhooks',
            'OpenAI SDK',
        ]

        for i, title in enumerate(skills):
            Item.objects.get_or_create(
                kind='skill',
                title=title,
                defaults={'order': i},
            )

        projects = [
            (
                'Escala Pro',
                'Gestão de equipes, escalas, folgas e feriados.',
                'Python · SQLite · Docker',
                'https://github.com/JoaoEmanoell/Escala-pro',
            ),
            (
                'SGE',
                'Sistema de gestão de estoque com dashboard e API REST.',
                'Python · Django · DRF',
                '',
            ),
        ]

        for i, (title, desc, tags, url) in enumerate(projects):
            Item.objects.get_or_create(
                kind='project',
                title=title,
                defaults={
                    'description': desc,
                    'tags': tags,
                    'url': url,
                    'order': i,
                },
            )

        self.stdout.write(
            self.style.SUCCESS('Conteúdo inicial preparado.')
        )

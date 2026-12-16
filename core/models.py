from django.db import models


class Profile(models.Model):
    photo = models.ImageField(
        upload_to='profile/',
        blank=True,
        null=True
    )
    headline_en = models.CharField(max_length=150, blank=True)
    bio_en = models.TextField(blank=True)
    name = models.CharField(max_length=100, default='João Emanoel')
    headline = models.CharField(max_length=150, default='Desenvolvedor Python')
    bio = models.TextField()
    github = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)
    email = models.EmailField(blank=True)
    resume_url = models.URLField(blank=True)

    def __str__(self):
        return self.name


class Item(models.Model):
    title_en = models.CharField(max_length=120, blank=True)
    description_en = models.TextField(blank=True)
    tags_en = models.CharField(max_length=200, blank=True)

    demo_username = models.CharField(max_length=100, blank=True)
    demo_password = models.CharField(max_length=100, blank=True)
    certificate_file = models.FileField(
        upload_to='certificates/',
        max_length=500,
        blank=True,
        null=True,
    )
    TYPES = [('project', 'Projeto'), ('skill', 'Habilidade'),
             ('certificate', 'Certificado'), ('experience', 'Experiência')]
    kind = models.CharField(max_length=20, choices=TYPES)
    title = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    tags = models.CharField(max_length=200, blank=True)
    url = models.URLField(blank=True)
    demo = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=0)
    visible = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return self.title


class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField(max_length=2000)
    created = models.DateTimeField(auto_now_add=True)
    read = models.BooleanField(default=False)

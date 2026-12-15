from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(name='Profile', fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('name', models.CharField(default='João Emanoel', max_length=100)), ('headline', models.CharField(default='Desenvolvedor Python', max_length=150)), ('bio', models.TextField()), ('github', models.URLField(blank=True)), ('linkedin', models.URLField(blank=True)), ('email', models.EmailField(blank=True, max_length=254)), ('resume_url', models.URLField(blank=True))]),
        migrations.CreateModel(name='Item', fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('kind', models.CharField(choices=[('project','Projeto'),('skill','Habilidade'),('certificate','Certificado'),('experience','Experiência')], max_length=20)), ('title', models.CharField(max_length=120)), ('description', models.TextField(blank=True)), ('tags', models.CharField(blank=True,max_length=200)), ('url', models.URLField(blank=True)), ('demo', models.URLField(blank=True)), ('order', models.PositiveIntegerField(default=0)), ('visible', models.BooleanField(default=True))], options={'ordering':['order','id']}),
        migrations.CreateModel(name='Contact', fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('name', models.CharField(max_length=100)), ('email', models.EmailField(max_length=254)), ('message', models.TextField(max_length=2000)), ('created', models.DateTimeField(auto_now_add=True)), ('read', models.BooleanField(default=False))]),
    ]

# Generated manually
from django.db import migrations, models
import django.db.models.deletion
from django.conf import settings
import django.utils.timezone

class Migration(migrations.Migration):
    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='Book',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=200, verbose_name='Título')),
                ('author', models.CharField(max_length=200, verbose_name='Autor')),
                ('isbn', models.CharField(max_length=30, unique=True, verbose_name='ISBN')),
                ('category', models.CharField(max_length=120, verbose_name='Categoría')),
                ('year', models.PositiveIntegerField(blank=True, null=True, verbose_name='Año de publicación')),
                ('cover_url', models.URLField(blank=True, verbose_name='Portada (URL)')),
                ('description', models.TextField(blank=True, verbose_name='Descripción')),
                ('total_copies', models.PositiveIntegerField(default=1, verbose_name='Copias totales')),
                ('available_copies', models.PositiveIntegerField(default=1, verbose_name='Copias disponibles')),
            ],
            options={'ordering': ['title']},
        ),
        migrations.CreateModel(
            name='Loan',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('borrowed_at', models.DateTimeField(default=django.utils.timezone.now, verbose_name='Prestado el')),
                ('due_at', models.DateTimeField(blank=True, null=True, verbose_name='Vence el')),
                ('returned_at', models.DateTimeField(blank=True, null=True, verbose_name='Devuelto el')),
                ('book', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='loans', to='library.book')),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='loans', to=settings.AUTH_USER_MODEL)),
            ],
            options={'ordering': ['-borrowed_at']},
        ),
    ]

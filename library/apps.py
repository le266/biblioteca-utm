from django.apps import AppConfig
from django.db.models.signals import post_migrate

class LibraryConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'library'

    def ready(self):
        from .seed import seed_books_if_empty
        post_migrate.connect(seed_books_if_empty, sender=self)

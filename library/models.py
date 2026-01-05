from django.conf import settings
from django.db import models
from django.utils import timezone

SOFTWARE_CATEGORIES = [
    ("Ingeniería de Software", "Ingeniería de Software"),
    ("Arquitectura de Software", "Arquitectura de Software"),
    ("Programación", "Programación"),
    ("Bases de Datos", "Bases de Datos"),
    ("Redes", "Redes"),
    ("Seguridad Informática", "Seguridad Informática"),
    ("DevOps", "DevOps"),
    ("Sistemas Operativos", "Sistemas Operativos"),
    ("Desarrollo Web", "Desarrollo Web"),
    ("Inteligencia Artificial", "Inteligencia Artificial"),
    ("Pruebas y QA", "Pruebas y QA"),
]

class Book(models.Model):
    title = models.CharField("Título", max_length=200)
    author = models.CharField("Autor", max_length=200)
    isbn = models.CharField("ISBN", max_length=30, unique=True)
    category = models.CharField("Categoría", max_length=120, choices=SOFTWARE_CATEGORIES)
    year = models.PositiveIntegerField("Año de publicación", null=True, blank=True)
    cover_url = models.URLField("Portada (URL)", blank=True)
    description = models.TextField("Descripción", blank=True)
    total_copies = models.PositiveIntegerField("Copias totales", default=1)
    available_copies = models.PositiveIntegerField("Copias disponibles", default=1)

    class Meta:
        ordering = ["title"]

    def __str__(self):
        return f"{self.title} ({self.isbn})"

class Loan(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="loans")
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="loans")
    borrowed_at = models.DateTimeField("Prestado el", default=timezone.now)
    due_at = models.DateTimeField("Vence el", null=True, blank=True)
    returned_at = models.DateTimeField("Devuelto el", null=True, blank=True)

    class Meta:
        ordering = ["-borrowed_at"]

    def is_active(self):
        return self.returned_at is None

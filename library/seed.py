from django.utils import timezone
from datetime import timedelta

def seed_books_if_empty(sender, **kwargs):
    from .models import Book
    if Book.objects.exists():
        return

    books = [
        {
            "title": "Clean Code: A Handbook of Agile Software Craftsmanship",
            "author": "Robert C. Martin",
            "isbn": "9780132350884",
            "category": "Ingeniería de Software",
            "year": 2008,
            "description": "Buenas prácticas para escribir código limpio, mantenible y entendible con ejemplos reales.",
        },
        {
            "title": "Clean Architecture: A Craftsman’s Guide to Software Structure and Design",
            "author": "Robert C. Martin",
            "isbn": "9780134494166",
            "category": "Arquitectura de Software",
            "year": 2017,
            "description": "Principios y patrones para diseñar sistemas escalables, testables y desacoplados.",
        },
        {
            "title": "Design Patterns: Elements of Reusable Object-Oriented Software",
            "author": "Erich Gamma; Richard Helm; Ralph Johnson; John Vlissides",
            "isbn": "9780201633610",
            "category": "Programación",
            "year": 1994,
            "description": "Patrones clásicos GoF para resolver problemas comunes en software orientado a objetos.",
        },
        {
            "title": "Refactoring: Improving the Design of Existing Code (2nd Edition)",
            "author": "Martin Fowler",
            "isbn": "9780134757599",
            "category": "Ingeniería de Software",
            "year": 2018,
            "description": "Técnicas de refactorización para mejorar código sin cambiar su comportamiento.",
        },
        {
            "title": "The Pragmatic Programmer: Your Journey to Mastery (20th Anniversary)",
            "author": "Andrew Hunt; David Thomas",
            "isbn": "9780135957059",
            "category": "Ingeniería de Software",
            "year": 2019,
            "description": "Hábitos y enfoques prácticos para desarrollar software de manera profesional.",
        },
        {
            "title": "Working Effectively with Legacy Code",
            "author": "Michael C. Feathers",
            "isbn": "9780131177055",
            "category": "Ingeniería de Software",
            "year": 2004,
            "description": "Estrategias para modificar sistemas heredados con seguridad y pruebas.",
        },
        {
            "title": "Introduction to Algorithms (3rd Edition)",
            "author": "Thomas H. Cormen; Charles E. Leiserson; Ronald L. Rivest; Clifford Stein",
            "isbn": "9780262033848",
            "category": "Programación",
            "year": 2009,
            "description": "Referencia completa de algoritmos y estructuras de datos para ingeniería de software.",
        },
        {
            "title": "Operating System Concepts",
            "author": "Abraham Silberschatz; Peter B. Galvin; Greg Gagne",
            "isbn": "9781118063330",
            "category": "Sistemas Operativos",
            "year": 2012,
            "description": "Procesos, memoria, concurrencia, archivos y conceptos base de sistemas operativos.",
        },
        {
            "title": "Computer Networking: A Top-Down Approach",
            "author": "James F. Kurose; Keith W. Ross",
            "isbn": "9780133594140",
            "category": "Redes",
            "year": 2012,
            "description": "Redes desde aplicaciones hasta capa física, con enfoque práctico.",
        },
        {
            "title": "Database System Concepts",
            "author": "Abraham Silberschatz; Henry F. Korth; S. Sudarshan",
            "isbn": "9780073523323",
            "category": "Bases de Datos",
            "year": 2010,
            "description": "Modelado, SQL, transacciones, índices y diseño de bases de datos.",
        },
        {
            "title": "Designing Data-Intensive Applications",
            "author": "Martin Kleppmann",
            "isbn": "9781449373320",
            "category": "Arquitectura de Software",
            "year": 2017,
            "description": "Sistemas distribuidos, consistencia, replicación y escalabilidad para apps intensivas en datos.",
        },
        {
            "title": "Software Engineering (10th Edition)",
            "author": "Ian Sommerville",
            "isbn": "9780133943030",
            "category": "Ingeniería de Software",
            "year": 2015,
            "description": "Requisitos, diseño, pruebas, procesos, mantenimiento y gestión de proyectos.",
        },
        {
            "title": "The Mythical Man-Month",
            "author": "Frederick P. Brooks Jr.",
            "isbn": "9780201835953",
            "category": "Gestión de Proyectos",
            "year": 1995,
            "description": "Lecciones clásicas sobre estimación, planificación y complejidad en proyectos de software.",
        },
        {
            "title": "Continuous Delivery",
            "author": "Jez Humble; David Farley",
            "isbn": "9780321601919",
            "category": "DevOps",
            "year": 2010,
            "description": "Automatización de builds, pruebas y despliegues para entregas frecuentes y seguras.",
        },
        {
            "title": "The Web Application Hacker’s Handbook",
            "author": "Dafydd Stuttard; Marcus Pinto",
            "isbn": "9781118026472",
            "category": "Seguridad Informática",
            "year": 2011,
            "description": "Fundamentos de seguridad web, vulnerabilidades comunes y cómo mitigarlas.",
        },
    ]

    for b in books:
        Book.objects.create(
            title=b["title"],
            author=b["author"],
            isbn=b["isbn"],
            category=b["category"],
            year=b.get("year"),
            cover_url=b.get("cover_url",""),
            description=b.get("description",""),
            total_copies=5,
            available_copies=5,
        )

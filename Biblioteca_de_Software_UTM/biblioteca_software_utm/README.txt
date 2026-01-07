BIBLIOTECA DE SOFTWARE UTM (Django)

1) Crear entorno virtual e instalar:
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   pip install -r requirements.txt

2) Migrar (AL HACER MIGRATE se cargan AUTOMÁTICAMENTE 15 libros de software):
   python manage.py migrate

3) Crear admin (opcional, para editar libros en /admin):
   python manage.py createsuperuser

4) Ejecutar:
   python manage.py runserver

Rutas:
- Inicio: /
- Libros: /libros/
- Mis préstamos: /prestamos/
- Admin: /admin/
- Registro: /accounts/registro/
- Login: /accounts/login/

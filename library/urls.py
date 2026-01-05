from django.urls import path
from . import views

urlpatterns = [
    path('libros/', views.books, name='books'),
    path('libros/<int:pk>/', views.book_detail, name='book_detail'),

    path('admin-libros/nuevo/', views.book_create, name='book_create'),
    path('admin-libros/<int:pk>/editar/', views.book_update, name='book_update'),
    path('admin-libros/<int:pk>/eliminar/', views.book_delete, name='book_delete'),

    path('libros/<int:pk>/prestar/', views.borrow_book, name='borrow_book'),
    path('prestamos/', views.loans, name='loans'),
    path('prestamos/<int:pk>/devolver/', views.return_loan, name='return_loan'),
]

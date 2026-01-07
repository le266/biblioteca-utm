from datetime import timedelta
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import BookForm
from .models import Book, Loan

def is_staff(user):
    return user.is_authenticated and user.is_staff

def books(request):
    q = request.GET.get("q", "").strip()
    qs = Book.objects.all()
    if q:
        qs = qs.filter(title__icontains=q) | qs.filter(author__icontains=q) | qs.filter(category__icontains=q) | qs.filter(isbn__icontains=q)
    return render(request, "library/book_list.html", {"books": qs, "q": q})

def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, "library/book_detail.html", {"book": book})

@user_passes_test(is_staff)
def book_create(request):
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Libro creado correctamente.")
            return redirect("books")
    else:
        form = BookForm()
    return render(request, "library/book_form.html", {"form": form, "title": "Nuevo libro"})

@user_passes_test(is_staff)
def book_update(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == "POST":
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            messages.success(request, "Libro actualizado.")
            return redirect("book_detail", pk=pk)
    else:
        form = BookForm(instance=book)
    return render(request, "library/book_form.html", {"form": form, "title": "Editar libro"})

@user_passes_test(is_staff)
def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == "POST":
        book.delete()
        messages.success(request, "Libro eliminado.")
        return redirect("books")
    return render(request, "library/book_delete.html", {"book": book})

@login_required
@transaction.atomic
def borrow_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method != "POST":
        return redirect("book_detail", pk=pk)
    if book.available_copies < 1:
        messages.error(request, "No hay copias disponibles.")
        return redirect("book_detail", pk=pk)

    # Evitar duplicar préstamo activo del mismo libro al mismo usuario
    if Loan.objects.filter(user=request.user, book=book, returned_at__isnull=True).exists():
        messages.info(request, "Ya tienes este libro en préstamo.")
        return redirect("loans")

    book.available_copies -= 1
    book.save()

    Loan.objects.create(
        user=request.user,
        book=book,
        borrowed_at=timezone.now(),
        due_at=timezone.now() + timedelta(days=14),
    )
    messages.success(request, "Préstamo realizado. Revisa 'Mis préstamos'.")
    return redirect("loans")

@login_required
@transaction.atomic
def return_loan(request, pk):
    loan = get_object_or_404(Loan, pk=pk, user=request.user)
    if request.method != "POST":
        return redirect("loans")
    if loan.returned_at is not None:
        return redirect("loans")

    loan.returned_at = timezone.now()
    loan.save()

    book = loan.book
    book.available_copies += 1
    if book.available_copies > book.total_copies:
        book.available_copies = book.total_copies
    book.save()

    messages.success(request, "Libro devuelto correctamente.")
    return redirect("loans")

@login_required
def loans(request):
    active = Loan.objects.filter(user=request.user, returned_at__isnull=True).select_related("book")
    history = Loan.objects.filter(user=request.user, returned_at__isnull=False).select_related("book")[:50]
    return render(request, "library/loan_list.html", {"active_loans": active, "history_loans": history})

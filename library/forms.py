from django import forms
from .models import Book

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ["title", "author", "isbn", "category", "year", "cover_url", "description", "total_copies", "available_copies"]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 5}),
        }

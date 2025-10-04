from django import forms
from .models import Book



class bookform(forms.ModelForm):
    class Meta:
        model=Book
        fields=['name', 'author', 'genres', 'published_date', 'description']
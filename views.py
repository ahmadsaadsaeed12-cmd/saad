from django.shortcuts import render

# Create your views here.

# library/views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Book
from .forms import bookform

@login_required
def book_list(request):
    # Show books only added by the current logged-in user
    books = Book.objects.filter(added_by=request.user)
    return render(request, 'base/book_list.html', {'books': books})

from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .forms import bookform  # make sure this matches the actual class name

@login_required
def add_book(request):
    if request.method == "POST":
        form = bookform(request.POST, request.FILES)  # include request.FILES if you're uploading files
        if form.is_valid():
            book = form.save(commit=False)
            book.added_by = request.user
            book.save()
            form.save_m2m()
            print("Form class:", type(bookform))
            print("Request method:", request.method)

            return redirect('book_list')
    else:
        form = bookform()

    return render(request, 'base/book_form.html', {'form': form})

@login_required
def book_edit(request, pk):
    book = get_object_or_404(Book, pk=pk, added_by=request.user)
    form = BookForm(request.POST or None, request.FILES or None, instance=book)
    if form.is_valid():
        form.save()
        return redirect('book_list')
    return render(request, 'base/book_form.html', {'form': form})

 # make sure this line exists

def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk, added_by=request.user)
    book.delete()
    return redirect('book_list')

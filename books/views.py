from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Book
from .forms import BookForm
from django.db.models import F
from .models import Book, Review
from .forms import BookForm, ReviewForm

from django.contrib.auth import views as auth_views

@login_required
def book_list(request):
    show_form = request.GET.get("add") == "yes"

    if request.method == "POST":
        form = BookForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Book added successfully.")
            return redirect('books_list')   # after add, back to list
    else:
        form = BookForm()

    books = Book.objects.all()

    # filters from GET
    q = request.GET.get("q", "").strip()            # book name
    lang = request.GET.get("lang", "").strip()      # language
    author = request.GET.get("author", "").strip()  # author
    status = request.GET.get("status", "").strip()  # status
    sort = request.GET.get("sort", "recent")        # sort option

    if q:
        books = books.filter(title__icontains=q)
    if lang:
        books = books.filter(language=lang)
    if author:
        books = books.filter(author__icontains=author)
    if status:
        books = books.filter(status=status)

    # sorting
    if sort == "oldest":
        books = books.order_by("created_at")
    elif sort == "title":
        books = books.order_by("title")
    elif sort == "rating_high":
        books = books.order_by(F("rating").desc(nulls_last=True))
    elif sort == "rating_low":
        books = books.order_by(F("rating").asc(nulls_last=True))
    else:  # "recent" default
        books = books.order_by("-created_at")

    context = {
        'form': form,
        'books': books,
        'show_form': show_form,
        'q': q,
        'filter_lang': lang,
        'filter_author': author,
        'filter_status': status,
        'sort': sort,
        'active_menu': 'books',
    }
    return render(request, 'books/book_list.html', context)

@login_required
def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == "POST":
        book.delete()
        messages.success(request, "Book deleted.")
        return redirect('books_list')
    return redirect('books_list')


@login_required
def review_book_list(request):
    """Page for the 'Reviews' menu: show all books with cover images."""
    books = Book.objects.all().order_by('title')
    return render(request, 'reviews/review_book_list.html', {'books': books})


@login_required
def book_reviews(request, book_id):
    """Show all reviews for a book + allow add/edit/delete for current user."""
    book = get_object_or_404(Book, pk=book_id)
    reviews = book.reviews.select_related('user')

    # current user's review if it exists
    try:
        user_review = Review.objects.get(book=book, user=request.user)
    except Review.DoesNotExist:
        user_review = None

    if request.method == "POST":
        # distinguish between create/update/delete
        if "delete_review" in request.POST and user_review:
            user_review.delete()
            messages.success(request, "Your review has been deleted.")
            return redirect('book_reviews', book_id=book.id)

        if user_review:
            form = ReviewForm(request.POST, instance=user_review)
        else:
            form = ReviewForm(request.POST)

        if form.is_valid():
            review = form.save(commit=False)
            review.book = book
            review.user = request.user
            review.save()
            if user_review:
                messages.success(request, "Your review has been updated.")
            else:
                messages.success(request, "Your review has been added.")
            return redirect('book_reviews', book_id=book.id)
    else:
        form = ReviewForm(instance=user_review)
    context = {
        'book': book,
        'reviews': reviews,
        'form': form,
        'user_review': user_review,
        'active_menu': 'reviews',
    }
    return render(request, 'reviews/book_reviews.html', context)

    context = {
        'book': book,
        'reviews': reviews,
        'form': form,
        'user_review': user_review,
    }
    return render(request, 'reviews/book_reviews.html', context)

def review_book_list(request):
    books = Book.objects.all().order_by('title')
    return render(request, 'reviews/review_book_list.html', {
        'books': books,
        'active_menu': 'reviews',
    })

def book_edit(request, pk):
    book = get_object_or_404(Book, pk=pk)

    if request.method == "POST":
        form = BookForm(request.POST, request.FILES, instance=book)
        if form.is_valid():
            form.save()
            messages.success(request, "Book updated successfully.")
            return redirect('books_list')
    else:
        form = BookForm(instance=book)

    # Load all books for the table
    books = Book.objects.all()  # you can add .order_by('-id') or similar if you want

    context = {
        "form": form,
        "book": book,          # used in template to detect edit mode
        "books": books,        # for the table
        "show_form": True,     # makes the form panel visible
        "active_menu": "books",

        # Default values for filters/sort used in the template
        "q": "",
        "filter_lang": "",
        "filter_author": "",
        "filter_status": "",
        "sort": "recent",
    }
    # IMPORTANT: use the SAME template as your list page
    return render(request, "books/book_list.html", context)
    # ^ change "books/books_list.html" to the actual filename of the template you pasted
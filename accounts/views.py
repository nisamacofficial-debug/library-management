from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from books.models import Book, Review 

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard')  # your URL name
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "accounts/login.html")



@login_required
def dashboard_view(request):
    # Overall stats
    total_books = Book.objects.count()
    total_reviews = Review.objects.count()
    active_readers = Review.objects.values('user').distinct().count()
    pending_reads = Book.objects.filter(status__in=['not_started', 'reading']).count()

    # Language-wise counts
    english_count = Book.objects.filter(language="English").count()
    malayalam_count = Book.objects.filter(language="Malayalam").count()
    hindi_count = Book.objects.filter(language="Hindi").count()

    context = {
        "total_books": total_books,
        "total_reviews": total_reviews,
        "active_readers": active_readers,
        "pending_reads": pending_reads,
        "english_count": english_count,
        "malayalam_count": malayalam_count,
        "hindi_count": hindi_count,
        "active_menu": "dashboard"
    }
    return render(request, "accounts/dashboard.html", context)
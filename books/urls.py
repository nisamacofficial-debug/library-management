from django.urls import path
from . import views

from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.book_list, name='books_list'),
    path('<int:pk>/delete/', views.book_delete, name='book_delete'),
      path('reviews/', views.review_book_list, name='reviews_books'),
    path('reviews/<int:book_id>/', views.book_reviews, name='book_reviews'),
    path("books/<int:pk>/edit/", views.book_edit, name="book_edit"),
    path("books/<int:pk>/delete/", views.book_delete, name="book_delete"),
]


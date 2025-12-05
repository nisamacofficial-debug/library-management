from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Book(models.Model):
    STATUS_CHOICES = [
        ('not_started', 'Not Started'),
        ('reading', 'Reading'),
        ('completed', 'Completed'),
    ]

    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100, blank=True)
    language = models.CharField(max_length=50, blank=True)
    price = models.DecimalField(max_digits=7, decimal_places=2, null=True, blank=True)
    purchased_on = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='not_started')
    location = models.CharField(max_length=100, blank=True, help_text="Shelf / rack position")
    rating = models.PositiveIntegerField(null=True, blank=True)  # optional overall rating
    review = models.TextField(blank=True)  # optional overall summary
    cover_image = models.URLField(blank=True, help_text="Link to cover image")  # 👈 NEW

    created_at = models.DateTimeField(auto_now_add=True)
    cover_image = models.ImageField(
        upload_to='book_covers/',
        blank=True,
        null=True,
        help_text="Upload cover image"
    )
    def __str__(self):
        return self.title


class Review(models.Model):
    RATING_CHOICES = [(i, str(i)) for i in range(1, 6)]

    book = models.ForeignKey(Book, related_name="reviews", on_delete=models.CASCADE)
    user = models.ForeignKey(User, related_name="book_reviews", on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField(choices=RATING_CHOICES)
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        unique_together = ('book', 'user')  # each user 1 review per book (optional, but useful)

    def __str__(self):
        return f"{self.book.title} - {self.user}"

from django.db import models

class Book(models.Model):
    STATUS_CHOICES = [
        ('not_started', 'Not Started'),
        ('reading', 'Reading'),
        ('completed', 'Completed'),
    ]

    title = models.CharField(max_length=200)
    language = models.CharField(max_length=50, blank=True)
    price = models.DecimalField(max_digits=7, decimal_places=2, null=True, blank=True)
    purchased_on = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='not_started')
    location = models.CharField(max_length=100, blank=True, help_text="Shelf / rack position")
    rating = models.PositiveIntegerField(null=True, blank=True)  # 1–5
    review = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

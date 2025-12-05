from django import forms
from .models import Book,Review

LANGUAGE_CHOICES = [
    ("", "---------"),
    ("English", "English"),
    ("Malayalam", "Malayalam"),
    ("Hindi", "Hindi"),
]

class BookForm(forms.ModelForm):
    language = forms.ChoiceField(
        choices=LANGUAGE_CHOICES,
        required=False,
        widget=forms.Select()
    )

    purchased_on = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={'type': 'date'})
    )

    class Meta:
        model = Book
        fields = ['title', 'author', 'language', 'price', 'purchased_on',
                  'status', 'location', 'rating', 'review', 'cover_image']


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'comment']
        widgets = {
            'rating': forms.Select(),
            'comment': forms.Textarea(attrs={'rows': 3}),
        }
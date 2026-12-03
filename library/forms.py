from django import forms
from .models import Book, Member

# Form for adding a new book
class BookForm(forms.ModelForm):

    class Meta: 
        model = Book
        fields = ["title", "author"]

# Form for adding a new member
class MemberForm(forms.ModelForm):

    class Meta:
        model = Member
        fields = ["name", "email"]

# Form for checking out a book
class CheckoutForm(forms.Form):

    # Only display available books
    book = forms.ModelChoiceField(
        queryset=Book.objects.filter(
            checked_out_by__isnull=True
        ),
        empty_label="Select a book"
    )

    # Display registered library members
    member = forms.ModelChoiceField(
        queryset=Member.objects.all(),
        empty_label="Select a member"
    )
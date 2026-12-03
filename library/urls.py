
from django.urls import path
from . import views


urlpatterns = [

    # Retrieves all books
    path(
        "books/",
        views.get_all_books,
        name="get_all_books"
    ),

    # Retrieves available books
    path(
        "books/available/",
        views.get_available_books,
        name="get_available_books"
    ),

    # Retrieves unavailable books
    path(
        "books/unavailable/",
        views.get_unavailable_books,
        name="get_unavailable_books"
    ),

    # Retrieves a member and their checked-out books
    path(
        "members/<int:member_id>/",
        views.get_member,
        name="get_member"
    ),

    # Original checkout functionality
    path(
        "checkout/<int:member_id>/<int:book_id>/",
        views.checkout_book,
        name="checkout_book"
    ),

    # Form for adding a new book
    path(
        "books/add/",
        views.add_book,
        name="add_book"
    ),

    # Form for adding a new member
    path(
        "members/add/",
        views.add_member,
        name="add_member"
    ),

    # Form for checking out a book
    path(
        "checkout/",
        views.checkout_book_form,
        name="checkout_book_form"
    ),
]

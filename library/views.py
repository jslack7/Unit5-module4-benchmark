
from django.shortcuts import render
from django.views.decorators.http import require_POST
from .models import Member, Book


# Retrieves all books from the database
def get_all_books(request):
    books = Book.objects.all()

    # Pass the books to the HTML template
    context = {
        "books": books
    }

    return render(request, "library/all_books.html", context)


# Retrieves books that are available
def get_available_books(request):
    books = Book.objects.filter(checked_out_by__isnull=True)

    context = {
        "books": books
    }

    return render(request, "library/available_books.html", context)


# Retrieves books that are checked out
def get_unavailable_books(request):
    books = Book.objects.filter(checked_out_by__isnull=False)

    context = {
        "books": books
    }

    return render(request, "library/unavailable_books.html", context)


# Retrieves a member and their checked-out books
def get_member(request, member_id):
    try:
        member = Member.objects.get(id=member_id)

        # Get books associated with this member
        books = member.books.all()

        context = {
            "member": member,
            "books": books
        }

        return render(request, "library/member.html", context)

    except Member.DoesNotExist:
        context = {
            "error": "Member not found"
        }

        return render(
            request,
            "library/error.html",
            context,
            status=404
        )


# Allows a member to check out an available book
@require_POST
def checkout_book(request, member_id, book_id):
    try:
        member = Member.objects.get(id=member_id)
        book = Book.objects.get(id=book_id)

        # Check if the book is already checked out
        if book.checked_out_by is not None:
            context = {
                "error": "Book is already checked out"
            }

            return render(
                request,
                "library/error.html",
                context,
                status=400
            )

        # Assign the book to the member
        book.checked_out_by = member
        book.save()

        context = {
            "message": "Book checked out successfully!",
            "book": book,
            "member": member
        }

        return render(
            request,
            "library/checkout_result.html",
            context
        )

    except Member.DoesNotExist:
        context = {
            "error": "Member not found"
        }

        return render(
            request,
            "library/error.html",
            context,
            status=404
        )

    except Book.DoesNotExist:
        context = {
            "error": "Book not found"
        }

        return render(
            request,
            "library/error.html",
            context,
            status=404
        )


from django.shortcuts import render, redirect
from django.views.decorators.http import require_POST
from .models import Member, Book
from .forms import BookForm, MemberForm, CheckoutForm


# Retrieves all books from the database
def get_all_books(request):
    books = Book.objects.all()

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


# Original checkout functionality
@require_POST
def checkout_book(request, member_id, book_id):
    try:
        member = Member.objects.get(id=member_id)
        book = Book.objects.get(id=book_id)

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


# Allows a user to add a new book
def add_book(request):

    # Process submitted form data
    if request.method == "POST":
        form = BookForm(request.POST)

        # Validate the submitted data
        if form.is_valid():

            # Save the new book to the database
            form.save()

            return redirect("get_all_books")

    # Display an empty form
    else:
        form = BookForm()

    context = {
        "form": form
    }

    return render(
        request,
        "library/add_book.html",
        context
    )


# Allows a user to add a new member
def add_member(request):

    # Process submitted form data
    if request.method == "POST":
        form = MemberForm(request.POST)

        # Validate the submitted data
        if form.is_valid():

            # Save the new member to the database
            member = form.save()

            return redirect(
                "get_member",
                member_id=member.id
            )

    # Display an empty form
    else:
        form = MemberForm()

    context = {
        "form": form
    }

    return render(
        request,
        "library/add_member.html",
        context
    )


# Allows a user to check out a book using a form
def checkout_book_form(request):

    # Process submitted form data
    if request.method == "POST":
        form = CheckoutForm(request.POST)

        # Validate the submitted data
        if form.is_valid():

            # Retrieve the selected book and member
            book = form.cleaned_data["book"]
            member = form.cleaned_data["member"]

            # Reuse the original checkout functionality
            return checkout_book(
                request,
                member_id=member.id,
                book_id=book.id
            )

    # Display an empty form
    else:
        form = CheckoutForm()

    context = {
        "form": form
    }

    return render(
        request,
        "library/checkout_book.html",
        context
    )

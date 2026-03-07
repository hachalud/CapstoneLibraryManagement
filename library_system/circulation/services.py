from django.db import transaction
from django.utils import timezone
from catalog.models import Book
from .models import Transaction

class CirculationService:
    @staticmethod
    def checkout_book(user, book_id, processor):
        """
        Logic for checking out a book.
        """
        with transaction.atomic():
            # Select for update prevents race conditions in high-traffic systems
            book = Book.objects.select_for_update().get(id=book_id)
            
            if book.available_copies <= 0:
                raise ValueError("This book is currently out of stock.")
            
            # 1. Create the Transaction record (Matching your ERD fields)
            loan = Transaction.objects.create(
                user=user,
                book=book,
                transaction_type='Borrow',
                due_date=timezone.now() + timezone.timedelta(days=14),
                status='Active',
                processed_by=processor
            )
            
            # 2. Update Book Inventory
            book.available_copies -= 1
            book.save()
            
            return loan

    @staticmethod
    def return_book(transaction_id):
        """
        Logic for returning a book.
        """
        with transaction.atomic():
            loan = Transaction.objects.select_for_update().get(id=transaction_id)
            
            if loan.status == 'Returned':
                raise ValueError("This book has already been returned.")
            
            # 1. Update Transaction
            loan.return_date = timezone.now()
            loan.status = 'Returned'
            loan.save()
            
            # 2. Update Book Inventory
            book = loan.book
            book.available_copies += 1
            book.save()
            
            return loan
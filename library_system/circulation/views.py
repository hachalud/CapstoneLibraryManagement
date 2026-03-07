from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Transaction
from .serializers import TransactionSerializer
from .services import CirculationService

class TransactionViewSet(viewsets.ModelViewSet):
    queryset = Transaction.objects.all()
    serializer_class = TransactionSerializer

    @action(detail=False, methods=['post'])
    def checkout(self, request):
        user_id = request.data.get('user_id')
        book_id = request.data.get('book_id')
        
        try:
            # In a real app, 'processed_by' would be the logged-in librarian (request.user)
            loan = CirculationService.checkout_book(
                user_id=user_id, 
                book_id=book_id, 
                processor=request.user 
            )
            return Response(TransactionSerializer(loan).data, status=status.HTTP_201_CREATED)
        except ValueError as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=True, methods=['post'])
    def return_item(self, request, pk=None):
        try:
            loan = CirculationService.return_book(transaction_id=pk)
            return Response({"message": "Book returned successfully"}, status=status.HTTP_200_OK)
        except ValueError as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
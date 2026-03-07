from rest_framework import serializers
from .models import Transaction

class TransactionSerializer(serializers.ModelSerializer):
    # We use StringRelatedField to show names instead of just IDs in the API
    user_name = serializers.ReadOnlyField(source='user.username')
    book_title = serializers.ReadOnlyField(source='book.title')

    class Meta:
        model = Transaction
        fields = [
            'id', 'user', 'user_name', 'book', 'book_title', 
            'transaction_type', 'transaction_date', 'due_date', 
            'return_date', 'status', 'fine_amount'
        ]
        read_only_fields = ['id']
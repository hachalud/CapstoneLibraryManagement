from rest_framework import serializers
from .models import Book

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = [
            'id', 'isbn', 'title', 'author', 'publisher', 
            'publication_year', 'total_copies', 'available_copies', 
            'shelf_location'
        ]
        read_only_fields = ['id']
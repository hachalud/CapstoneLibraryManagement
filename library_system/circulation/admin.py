from django.contrib import admin
from .models import Transaction

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ('user', 'book', 'transaction_type', 'status', 'due_date')
    list_filter = ('status', 'transaction_type')
    search_fields = ('user__username', 'book__title')
    readonly_fields = ('created_at', 'updated_at') # Automatically set by your model
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Role, Permission

# This registers the User model with your custom display logic
@admin.register(User)
class UserAdmin(BaseUserAdmin):
    # This list_display controls the columns you see in the dashboard
    list_display = ('username', 'role', 'phone', 'status', 'is_staff')
    
    # This adds the custom fields to the edit page when you click on a user
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Library Profile', {'fields': ('role', 'phone', 'address', 'status')}),
    )

@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ('role_name', 'description')

@admin.register(Permission)
class PermissionAdmin(admin.ModelAdmin):
    list_display = ('permission_name', 'resource', 'action')
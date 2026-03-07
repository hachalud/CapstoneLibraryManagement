from django.contrib.auth.models import AbstractUser, Group, Permission as DjangoPermission
from django.db import models

class Permission(models.Model):
    permission_name = models.CharField(max_length=50, unique=True)
    resource = models.CharField(max_length=50) 
    action = models.CharField(max_length=20)   
    description = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"{self.resource}:{self.action}"

class Role(models.Model):
    role_name = models.CharField(max_length=50, unique=True)
    description = models.CharField(max_length=255, blank=True)
    permissions = models.ManyToManyField(Permission, related_name="roles")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.role_name

class User(AbstractUser):
    # Overriding groups and user_permissions to avoid clashes with auth.User
    groups = models.ManyToManyField(
        Group,
        verbose_name='groups',
        blank=True,
        help_text='The groups this user belongs to.',
        related_name="custom_user_set",
        related_query_name="user",
    )
    user_permissions = models.ManyToManyField(
        DjangoPermission,
        verbose_name='user permissions',
        blank=True,
        help_text='Specific permissions for this user.',
        related_name="custom_user_set",
        related_query_name="user",
    )

    role = models.ForeignKey(Role, on_delete=models.SET_NULL, null=True, related_name="users")
    phone = models.CharField(max_length=15, blank=True)
    address = models.CharField(max_length=255, blank=True)
    status = models.CharField(max_length=10, default='Active')
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.username
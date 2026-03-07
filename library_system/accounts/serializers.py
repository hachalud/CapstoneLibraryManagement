from rest_framework import serializers
from .models import User, Role, Permission

class PermissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Permission
        fields = '__all__'

class RoleSerializer(serializers.ModelSerializer):
    permissions = PermissionSerializer(many=True, read_only=True)
    permission_ids = serializers.PrimaryKeyRelatedField(
        many=True, write_only=True, queryset=Permission.objects.all(), source='permissions'
    )

    class Meta:
        model = Role
        fields = ['id', 'role_name', 'description', 'permissions', 'permission_ids', 'created_at']

class UserSerializer(serializers.ModelSerializer):
    role_name = serializers.ReadOnlyField(source='role.role_name')

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'full_name', 'phone', 'address', 'role', 'role_name', 'status']
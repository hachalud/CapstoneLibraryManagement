from rest_framework import permissions

class HasRequiredPermission(permissions.BasePermission):
    """
    Checks if the user's Role has the specific permission for the resource.
    """
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
            
        # Example logic: Get the action from the view (e.g., 'destroy' -> 'DELETE')
        action_map = {'post': 'CREATE', 'get': 'READ', 'put': 'UPDATE', 'delete': 'DELETE'}
        required_action = action_map.get(request.method.lower(), 'READ')
        
        # Check database for permission (Linked to your ERD PERMISSIONS table)
        return request.user.role.permissions.filter(
            action=required_action
        ).exists()
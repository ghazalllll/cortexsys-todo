# accounts/permissions.py
from rest_framework.permissions import BasePermission

class IsSelfOrAdmin(BasePermission):
    message = "You can only access your own profile."

    def has_object_permission(self, request, view, obj):
        # obj => User instance
        return obj.pk == getattr(request.user, "pk", None) or request.user.is_staff

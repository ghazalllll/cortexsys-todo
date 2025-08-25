# tasks/permissions.py
from rest_framework.permissions import BasePermission

class IsTaskOwner(BasePermission):
    message = "You can only access your own tasks."

    def has_object_permission(self, request, view, obj):
        # obj => Task instance
        return obj.user_id == getattr(request.user, "id", None)

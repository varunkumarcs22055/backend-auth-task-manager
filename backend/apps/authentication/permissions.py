"""
Custom permission classes for role-based access control.
"""
from rest_framework import permissions
from .models import UserRole


class IsAdminRole(permissions.BasePermission):
    """
    Permission class that only allows users with ADMIN role.
    """
    
    message = 'Admin access required.'
    
    def has_permission(self, request, view):
        """Check if user is authenticated and has admin role."""
        return (
            request.user and
            request.user.is_authenticated and
            request.user.role == UserRole.ADMIN
        )


class IsOwnerOrAdmin(permissions.BasePermission):
    """
    Permission class that allows resource owners or admins.
    Expects the view's object to have an 'owner' attribute.
    """
    
    message = 'You do not have permission to access this resource.'
    
    def has_object_permission(self, request, view, obj):
        """Check if user is the owner or an admin."""
        if not request.user or not request.user.is_authenticated:
            return False
        
        # Admins can access any resource
        if request.user.role == UserRole.ADMIN:
            return True
        
        # Check ownership - supports both 'owner' and 'user' attributes
        owner = getattr(obj, 'owner', None) or getattr(obj, 'user', None)
        return owner == request.user


class IsOwner(permissions.BasePermission):
    """
    Permission class that only allows resource owners.
    """
    
    message = 'You can only access your own resources.'
    
    def has_object_permission(self, request, view, obj):
        """Check if user is the owner."""
        if not request.user or not request.user.is_authenticated:
            return False
        
        # Check ownership
        owner = getattr(obj, 'owner', None) or getattr(obj, 'user', None)
        return owner == request.user


class AllowAny(permissions.BasePermission):
    """
    Permission class that allows any access (for public endpoints).
    """
    
    def has_permission(self, request, view):
        return True

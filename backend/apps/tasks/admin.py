"""
Django admin configuration for Task model.
"""
from django.contrib import admin
from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    """Admin configuration for Task model."""
    
    list_display = ('title', 'status', 'owner', 'created_at', 'updated_at')
    list_filter = ('status', 'created_at', 'owner')
    search_fields = ('title', 'description', 'owner__email')
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        (None, {'fields': ('title', 'description', 'status')}),
        ('Ownership', {'fields': ('owner',)}),
        ('Timestamps', {'fields': ('created_at', 'updated_at')}),
    )
    
    raw_id_fields = ('owner',)

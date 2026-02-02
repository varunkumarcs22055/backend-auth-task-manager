"""
Task model for task management functionality.
"""
from django.db import models
from django.conf import settings


class TaskStatus(models.TextChoices):
    """Task status choices."""
    PENDING = 'pending', 'Pending'
    COMPLETED = 'completed', 'Completed'


class Task(models.Model):
    """
    Task model for user task management.
    
    Attributes:
        title: Task title
        description: Detailed task description
        status: Task status (pending or completed)
        owner: Reference to the user who owns this task
        created_at: Timestamp when task was created
        updated_at: Timestamp when task was last updated
    """
    
    title = models.CharField(
        max_length=255,
        help_text='Task title'
    )
    description = models.TextField(
        blank=True,
        default='',
        help_text='Detailed task description'
    )
    status = models.CharField(
        max_length=20,
        choices=TaskStatus.choices,
        default=TaskStatus.PENDING,
        db_index=True,
        help_text='Task status'
    )
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='tasks',
        help_text='User who owns this task'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text='Timestamp when task was created'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text='Timestamp when task was last updated'
    )
    
    class Meta:
        verbose_name = 'task'
        verbose_name_plural = 'tasks'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['owner', '-created_at']),
            models.Index(fields=['status', '-created_at']),
        ]
    
    def __str__(self):
        return f'{self.title} ({self.status})'
    
    @property
    def is_completed(self):
        """Check if task is completed."""
        return self.status == TaskStatus.COMPLETED

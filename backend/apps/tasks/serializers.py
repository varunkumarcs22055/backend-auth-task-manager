"""
Serializers for task management endpoints.
"""
from rest_framework import serializers
from .models import Task, TaskStatus
from apps.authentication.serializers import UserProfileSerializer


class TaskSerializer(serializers.ModelSerializer):
    """
    Full task serializer with owner information.
    Used for listing and retrieving tasks.
    """
    
    owner = serializers.SerializerMethodField()
    is_completed = serializers.BooleanField(read_only=True)
    
    class Meta:
        model = Task
        fields = [
            'id',
            'title',
            'description',
            'status',
            'is_completed',
            'owner',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['id', 'owner', 'created_at', 'updated_at']
    
    def get_owner(self, obj):
        """Get owner information."""
        return {
            'id': obj.owner.id,
            'email': obj.owner.email,
            'full_name': obj.owner.full_name,
        }


class TaskCreateSerializer(serializers.ModelSerializer):
    """
    Serializer for task creation.
    Automatically assigns the authenticated user as owner.
    """
    
    class Meta:
        model = Task
        fields = [
            'id',
            'title',
            'description',
            'status',
            'created_at',
        ]
        read_only_fields = ['id', 'created_at']
        extra_kwargs = {
            'title': {'required': True},
            'description': {'required': False},
            'status': {'required': False},
        }
    
    def validate_title(self, value):
        """Validate task title."""
        title = value.strip()
        if len(title) < 3:
            raise serializers.ValidationError('Title must be at least 3 characters long.')
        return title
    
    def create(self, validated_data):
        """Create task with owner from request context."""
        request = self.context.get('request')
        validated_data['owner'] = request.user
        return super().create(validated_data)


class TaskUpdateSerializer(serializers.ModelSerializer):
    """
    Serializer for task updates.
    Supports partial updates.
    """
    
    class Meta:
        model = Task
        fields = [
            'id',
            'title',
            'description',
            'status',
            'updated_at',
        ]
        read_only_fields = ['id', 'updated_at']
    
    def validate_title(self, value):
        """Validate task title if provided."""
        if value:
            title = value.strip()
            if len(title) < 3:
                raise serializers.ValidationError('Title must be at least 3 characters long.')
            return title
        return value
    
    def validate_status(self, value):
        """Validate status value."""
        if value and value not in [TaskStatus.PENDING, TaskStatus.COMPLETED]:
            raise serializers.ValidationError(
                f'Status must be either "{TaskStatus.PENDING}" or "{TaskStatus.COMPLETED}".'
            )
        return value


class TaskListSerializer(serializers.ModelSerializer):
    """
    Lightweight serializer for task listing.
    Excludes owner details for performance.
    """
    
    class Meta:
        model = Task
        fields = [
            'id',
            'title',
            'status',
            'created_at',
        ]


class AdminTaskSerializer(serializers.ModelSerializer):
    """
    Admin serializer for viewing all tasks.
    Includes full owner information.
    """
    
    owner = UserProfileSerializer(read_only=True)
    
    class Meta:
        model = Task
        fields = [
            'id',
            'title',
            'description',
            'status',
            'owner',
            'created_at',
            'updated_at',
        ]

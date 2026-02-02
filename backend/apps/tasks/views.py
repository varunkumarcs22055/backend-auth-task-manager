"""
Views for task management endpoints.
"""
import logging
from rest_framework import status, viewsets, generics
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from .models import Task
from .serializers import (
    TaskSerializer,
    TaskCreateSerializer,
    TaskUpdateSerializer,
    AdminTaskSerializer,
)
from apps.authentication.permissions import IsAdminRole, IsOwnerOrAdmin

logger = logging.getLogger('api')


class TaskViewSet(viewsets.ModelViewSet):
    """
    Task Management ViewSet
    
    Provides CRUD operations for tasks.
    Users can only access their own tasks.
    """
    
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        """Return appropriate serializer based on action."""
        if self.action == 'create':
            return TaskCreateSerializer
        elif self.action in ['update', 'partial_update']:
            return TaskUpdateSerializer
        return TaskSerializer
    
    def get_queryset(self):
        """Return tasks belonging to the authenticated user."""
        return Task.objects.filter(owner=self.request.user).order_by('-created_at')
    
    def get_permissions(self):
        """Set permissions based on action."""
        if self.action in ['update', 'partial_update', 'destroy', 'retrieve']:
            return [IsAuthenticated(), IsOwnerOrAdmin()]
        return [IsAuthenticated()]
    
    @swagger_auto_schema(
        operation_id='tasks_list',
        operation_description='List all tasks for the authenticated user',
        responses={
            200: TaskSerializer(many=True),
            401: 'Unauthorized',
        },
        tags=['Tasks']
    )
    def list(self, request, *args, **kwargs):
        """List user's tasks."""
        queryset = self.get_queryset()
        page = self.paginate_queryset(queryset)
        
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response({
                'success': True,
                'data': serializer.data
            })
        
        serializer = self.get_serializer(queryset, many=True)
        return Response({
            'success': True,
            'count': queryset.count(),
            'data': serializer.data
        }, status=status.HTTP_200_OK)
    
    @swagger_auto_schema(
        operation_id='tasks_create',
        operation_description='Create a new task',
        request_body=TaskCreateSerializer,
        responses={
            201: TaskSerializer,
            400: 'Validation error',
            401: 'Unauthorized',
        },
        tags=['Tasks']
    )
    def create(self, request, *args, **kwargs):
        """Create a new task."""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        task = serializer.save()
        
        logger.info(f"Task created: {task.id} by user {request.user.email}")
        
        return Response({
            'success': True,
            'message': 'Task created successfully',
            'data': TaskSerializer(task).data
        }, status=status.HTTP_201_CREATED)
    
    @swagger_auto_schema(
        operation_id='tasks_retrieve',
        operation_description='Get a specific task by ID',
        responses={
            200: TaskSerializer,
            401: 'Unauthorized',
            403: 'Forbidden - Not your task',
            404: 'Task not found',
        },
        tags=['Tasks']
    )
    def retrieve(self, request, *args, **kwargs):
        """Get a specific task."""
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response({
            'success': True,
            'data': serializer.data
        }, status=status.HTTP_200_OK)
    
    @swagger_auto_schema(
        operation_id='tasks_update',
        operation_description='Update a task (full update)',
        request_body=TaskUpdateSerializer,
        responses={
            200: TaskSerializer,
            400: 'Validation error',
            401: 'Unauthorized',
            403: 'Forbidden - Not your task',
            404: 'Task not found',
        },
        tags=['Tasks']
    )
    def update(self, request, *args, **kwargs):
        """Update a task (full update)."""
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        task = serializer.save()
        
        logger.info(f"Task updated: {task.id} by user {request.user.email}")
        
        return Response({
            'success': True,
            'message': 'Task updated successfully',
            'data': TaskSerializer(task).data
        }, status=status.HTTP_200_OK)
    
    @swagger_auto_schema(
        operation_id='tasks_partial_update',
        operation_description='Update a task (partial update)',
        request_body=TaskUpdateSerializer,
        responses={
            200: TaskSerializer,
            400: 'Validation error',
            401: 'Unauthorized',
            403: 'Forbidden - Not your task',
            404: 'Task not found',
        },
        tags=['Tasks']
    )
    def partial_update(self, request, *args, **kwargs):
        """Update a task (partial update)."""
        kwargs['partial'] = True
        return self.update(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_id='tasks_delete',
        operation_description='Delete a task',
        responses={
            204: 'Task deleted successfully',
            401: 'Unauthorized',
            403: 'Forbidden - Not your task',
            404: 'Task not found',
        },
        tags=['Tasks']
    )
    def destroy(self, request, *args, **kwargs):
        """Delete a task."""
        instance = self.get_object()
        task_id = instance.id
        instance.delete()
        
        logger.info(f"Task deleted: {task_id} by user {request.user.email}")
        
        return Response({
            'success': True,
            'message': 'Task deleted successfully'
        }, status=status.HTTP_200_OK)


class AdminTaskListView(generics.ListAPIView):
    """
    Admin Task List Endpoint
    
    List all tasks in the system (admin only).
    """
    
    serializer_class = AdminTaskSerializer
    permission_classes = [IsAuthenticated, IsAdminRole]
    queryset = Task.objects.all().select_related('owner').order_by('-created_at')
    
    @swagger_auto_schema(
        operation_id='admin_list_tasks',
        operation_description='List all tasks in the system (admin only)',
        responses={
            200: AdminTaskSerializer(many=True),
            401: 'Unauthorized',
            403: 'Forbidden - Admin access required',
        },
        tags=['Admin']
    )
    def get(self, request, *args, **kwargs):
        """List all tasks."""
        queryset = self.get_queryset()
        page = self.paginate_queryset(queryset)
        
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response({
                'success': True,
                'data': serializer.data
            })
        
        serializer = self.get_serializer(queryset, many=True)
        return Response({
            'success': True,
            'count': queryset.count(),
            'data': serializer.data
        }, status=status.HTTP_200_OK)

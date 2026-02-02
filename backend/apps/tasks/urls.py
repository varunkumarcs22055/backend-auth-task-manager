"""
URL configuration for task endpoints.
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TaskViewSet, AdminTaskListView

app_name = 'tasks'

# Create router for task viewset
router = DefaultRouter()
router.register(r'', TaskViewSet, basename='task')

urlpatterns = router.urls

# Admin endpoints
admin_urlpatterns = [
    path('tasks/', AdminTaskListView.as_view(), name='admin_tasks'),
]

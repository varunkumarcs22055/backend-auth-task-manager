"""
API v1 URL configuration.
All versioned API endpoints are defined here.
"""
from django.urls import path, include
from apps.authentication.urls import urlpatterns as auth_urls, admin_urlpatterns as auth_admin_urls
from apps.tasks.urls import urlpatterns as task_urls, admin_urlpatterns as task_admin_urls

app_name = 'api_v1'

urlpatterns = [
    # Authentication endpoints: /api/v1/auth/
    path('auth/', include((auth_urls, 'authentication'))),
    
    # Task endpoints: /api/v1/tasks/
    path('tasks/', include((task_urls, 'tasks'))),
    
    # Admin endpoints: /api/v1/admin/
    path('admin/', include(auth_admin_urls + task_admin_urls)),
]

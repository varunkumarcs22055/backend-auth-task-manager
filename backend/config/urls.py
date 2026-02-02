"""
URL configuration for PrimeTrade project.
"""
from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

# Swagger/OpenAPI Schema Configuration
schema_view = get_schema_view(
    openapi.Info(
        title="PrimeTrade API",
        default_version='v1',
        description="""
        PrimeTrade Backend API Documentation
        
        ## Authentication
        This API uses JWT (JSON Web Token) authentication. 
        
        To authenticate:
        1. Register a new account via `/api/v1/auth/register`
        2. Login via `/api/v1/auth/login` to receive access and refresh tokens
        3. Include the access token in the Authorization header: `Bearer <access_token>`
        
        ## Roles
        - **USER**: Can manage their own tasks
        - **ADMIN**: Can view all users and tasks
        
        ## Token Refresh
        Access tokens expire after 15 minutes. Use `/api/v1/auth/token/refresh` with your refresh token to get a new access token.
        """,
        terms_of_service="https://www.primetrade.com/terms/",
        contact=openapi.Contact(email="support@primetrade.com"),
        license=openapi.License(name="MIT License"),
    ),
    public=True,
    permission_classes=[permissions.AllowAny],
)

urlpatterns = [
    # Django Admin
    path('admin/', admin.site.urls),
    
    # API v1 Routes
    path('api/v1/', include('api.v1.urls')),
    
    # Swagger Documentation
    re_path(
        r'^swagger(?P<format>\.json|\.yaml)$',
        schema_view.without_ui(cache_timeout=0),
        name='schema-json'
    ),
    path(
        'swagger/',
        schema_view.with_ui('swagger', cache_timeout=0),
        name='schema-swagger-ui'
    ),
    path(
        'redoc/',
        schema_view.with_ui('redoc', cache_timeout=0),
        name='schema-redoc'
    ),
]

# Custom error handlers
handler404 = 'core.exceptions.custom_404_handler'
handler500 = 'core.exceptions.custom_500_handler'

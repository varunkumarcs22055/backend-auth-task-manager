"""
Views for authentication endpoints.
"""
import logging
from rest_framework import status, generics
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.views import TokenRefreshView
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from .models import User
from .serializers import (
    UserRegistrationSerializer,
    UserLoginSerializer,
    UserProfileSerializer,
    UserListSerializer,
)
from .permissions import IsAdminRole

logger = logging.getLogger('authentication')


class RegisterView(generics.CreateAPIView):
    """
    User Registration Endpoint
    
    Register a new user account with email and password.
    """
    
    serializer_class = UserRegistrationSerializer
    permission_classes = [AllowAny]
    
    @swagger_auto_schema(
        operation_id='auth_register',
        operation_description='Register a new user account',
        responses={
            201: openapi.Response(
                description='User registered successfully',
                schema=openapi.Schema(
                    type=openapi.TYPE_OBJECT,
                    properties={
                        'success': openapi.Schema(type=openapi.TYPE_BOOLEAN),
                        'message': openapi.Schema(type=openapi.TYPE_STRING),
                        'data': openapi.Schema(
                            type=openapi.TYPE_OBJECT,
                            properties={
                                'user': openapi.Schema(type=openapi.TYPE_OBJECT),
                                'tokens': openapi.Schema(type=openapi.TYPE_OBJECT),
                            }
                        ),
                    }
                )
            ),
            400: 'Validation error',
        },
        tags=['Authentication']
    )
    def post(self, request, *args, **kwargs):
        """Handle user registration."""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        user = serializer.save()
        
        # Generate tokens for the new user
        login_serializer = UserLoginSerializer(context={'request': request})
        tokens = login_serializer.get_tokens(user)
        
        logger.info(f"User registered successfully: {user.email}")
        
        return Response({
            'success': True,
            'message': 'User registered successfully',
            'data': {
                'user': UserProfileSerializer(user).data,
                'tokens': tokens,
            }
        }, status=status.HTTP_201_CREATED)


class LoginView(APIView):
    """
    User Login Endpoint
    
    Authenticate with email and password to receive JWT tokens.
    """
    
    permission_classes = [AllowAny]
    
    @swagger_auto_schema(
        operation_id='auth_login',
        operation_description='Login with email and password to receive JWT tokens',
        request_body=UserLoginSerializer,
        responses={
            200: openapi.Response(
                description='Login successful',
                schema=openapi.Schema(
                    type=openapi.TYPE_OBJECT,
                    properties={
                        'success': openapi.Schema(type=openapi.TYPE_BOOLEAN),
                        'message': openapi.Schema(type=openapi.TYPE_STRING),
                        'data': openapi.Schema(
                            type=openapi.TYPE_OBJECT,
                            properties={
                                'user': openapi.Schema(type=openapi.TYPE_OBJECT),
                                'tokens': openapi.Schema(type=openapi.TYPE_OBJECT),
                            }
                        ),
                    }
                )
            ),
            400: 'Invalid credentials',
        },
        tags=['Authentication']
    )
    def post(self, request):
        """Handle user login."""
        serializer = UserLoginSerializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        
        user = serializer.validated_data['user']
        tokens = serializer.get_tokens(user)
        
        return Response({
            'success': True,
            'message': 'Login successful',
            'data': {
                'user': UserProfileSerializer(user).data,
                'tokens': tokens,
            }
        }, status=status.HTTP_200_OK)


class ProfileView(generics.RetrieveAPIView):
    """
    User Profile Endpoint
    
    Get the authenticated user's profile information.
    """
    
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticated]
    
    @swagger_auto_schema(
        operation_id='auth_me',
        operation_description='Get the current authenticated user profile',
        responses={
            200: openapi.Response(
                description='User profile',
                schema=openapi.Schema(
                    type=openapi.TYPE_OBJECT,
                    properties={
                        'success': openapi.Schema(type=openapi.TYPE_BOOLEAN),
                        'data': openapi.Schema(type=openapi.TYPE_OBJECT),
                    }
                )
            ),
            401: 'Unauthorized',
        },
        tags=['Authentication']
    )
    def get(self, request):
        """Get current user profile."""
        serializer = self.get_serializer(request.user)
        return Response({
            'success': True,
            'data': serializer.data
        }, status=status.HTTP_200_OK)


class AdminUserListView(generics.ListAPIView):
    """
    Admin User List Endpoint
    
    List all users in the system (admin only).
    """
    
    serializer_class = UserListSerializer
    permission_classes = [IsAuthenticated, IsAdminRole]
    queryset = User.objects.all().order_by('-created_at')
    
    @swagger_auto_schema(
        operation_id='admin_list_users',
        operation_description='List all users (admin only)',
        responses={
            200: UserListSerializer(many=True),
            401: 'Unauthorized',
            403: 'Forbidden - Admin access required',
        },
        tags=['Admin']
    )
    def get(self, request, *args, **kwargs):
        """List all users."""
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
            'data': serializer.data
        }, status=status.HTTP_200_OK)


class CustomTokenRefreshView(TokenRefreshView):
    """
    Token Refresh Endpoint
    
    Refresh an expired access token using a valid refresh token.
    """
    
    @swagger_auto_schema(
        operation_id='auth_token_refresh',
        operation_description='Refresh access token using refresh token',
        responses={
            200: 'New access token',
            401: 'Invalid or expired refresh token',
        },
        tags=['Authentication']
    )
    def post(self, request, *args, **kwargs):
        """Refresh access token."""
        response = super().post(request, *args, **kwargs)
        
        if response.status_code == 200:
            return Response({
                'success': True,
                'message': 'Token refreshed successfully',
                'data': response.data
            }, status=status.HTTP_200_OK)
        
        return response

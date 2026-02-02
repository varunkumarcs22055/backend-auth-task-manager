"""
Custom exception handling for consistent API error responses.
"""
import logging
from rest_framework.views import exception_handler
from rest_framework.exceptions import (
    AuthenticationFailed,
    NotAuthenticated,
    PermissionDenied,
    ValidationError,
    NotFound,
)
from rest_framework.response import Response
from rest_framework import status
from django.http import JsonResponse
from django.core.exceptions import ObjectDoesNotExist

logger = logging.getLogger('api')


class APIException(Exception):
    """Base exception for API errors."""
    
    def __init__(self, message, code='API_ERROR', status_code=400, details=None):
        self.message = message
        self.code = code
        self.status_code = status_code
        self.details = details or {}
        super().__init__(self.message)


class ResourceNotFoundError(APIException):
    """Raised when a requested resource is not found."""
    
    def __init__(self, resource_name='Resource', resource_id=None):
        message = f'{resource_name} not found'
        if resource_id:
            message = f'{resource_name} with ID {resource_id} not found'
        super().__init__(
            message=message,
            code='RESOURCE_NOT_FOUND',
            status_code=404
        )


class UnauthorizedError(APIException):
    """Raised when user is not authenticated."""
    
    def __init__(self, message='Authentication required'):
        super().__init__(
            message=message,
            code='UNAUTHORIZED',
            status_code=401
        )


class ForbiddenError(APIException):
    """Raised when user lacks permission."""
    
    def __init__(self, message='You do not have permission to perform this action'):
        super().__init__(
            message=message,
            code='FORBIDDEN',
            status_code=403
        )


class BadRequestError(APIException):
    """Raised for invalid request data."""
    
    def __init__(self, message='Invalid request data', details=None):
        super().__init__(
            message=message,
            code='BAD_REQUEST',
            status_code=400,
            details=details
        )


def format_error_response(code, message, details=None, status_code=400):
    """Format a consistent error response."""
    response_data = {
        'success': False,
        'error': {
            'code': code,
            'message': message,
        }
    }
    if details:
        response_data['error']['details'] = details
    return response_data


def custom_exception_handler(exc, context):
    """
    Custom exception handler for Django REST Framework.
    Provides consistent error response format across all API endpoints.
    """
    # Get the request for logging
    request = context.get('request')
    view = context.get('view')
    
    # Log the exception
    logger.error(
        f"Exception in {view.__class__.__name__ if view else 'Unknown'}: "
        f"{type(exc).__name__}: {str(exc)}",
        exc_info=True
    )
    
    # Handle custom API exceptions
    if isinstance(exc, APIException):
        return Response(
            format_error_response(
                code=exc.code,
                message=exc.message,
                details=exc.details
            ),
            status=exc.status_code
        )
    
    # Handle DRF validation errors
    if isinstance(exc, ValidationError):
        return Response(
            format_error_response(
                code='VALIDATION_ERROR',
                message='Invalid input data',
                details=exc.detail
            ),
            status=status.HTTP_400_BAD_REQUEST
        )
    
    # Handle authentication errors
    if isinstance(exc, (AuthenticationFailed, NotAuthenticated)):
        return Response(
            format_error_response(
                code='AUTHENTICATION_FAILED',
                message=str(exc.detail) if hasattr(exc, 'detail') else 'Authentication failed'
            ),
            status=status.HTTP_401_UNAUTHORIZED
        )
    
    # Handle permission errors
    if isinstance(exc, PermissionDenied):
        return Response(
            format_error_response(
                code='FORBIDDEN',
                message=str(exc.detail) if hasattr(exc, 'detail') else 'Permission denied'
            ),
            status=status.HTTP_403_FORBIDDEN
        )
    
    # Handle not found errors
    if isinstance(exc, (NotFound, ObjectDoesNotExist)):
        return Response(
            format_error_response(
                code='NOT_FOUND',
                message='Resource not found'
            ),
            status=status.HTTP_404_NOT_FOUND
        )
    
    # Call REST framework's default exception handler for other cases
    response = exception_handler(exc, context)
    
    if response is not None:
        # Wrap the response in our standard format
        custom_response_data = format_error_response(
            code='API_ERROR',
            message=str(response.data) if isinstance(response.data, str) else 'An error occurred',
            details=response.data if isinstance(response.data, dict) else None
        )
        response.data = custom_response_data
        return response
    
    # Handle unexpected errors
    logger.exception(f"Unhandled exception: {exc}")
    return Response(
        format_error_response(
            code='INTERNAL_ERROR',
            message='An unexpected error occurred'
        ),
        status=status.HTTP_500_INTERNAL_SERVER_ERROR
    )


def custom_404_handler(request, exception=None):
    """Custom 404 handler for non-API routes."""
    return JsonResponse(
        format_error_response(
            code='NOT_FOUND',
            message='The requested resource was not found'
        ),
        status=404
    )


def custom_500_handler(request):
    """Custom 500 handler for server errors."""
    return JsonResponse(
        format_error_response(
            code='INTERNAL_ERROR',
            message='An internal server error occurred'
        ),
        status=500
    )

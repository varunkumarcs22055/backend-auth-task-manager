"""
Custom middleware for request logging and processing.
"""
import logging
import time
import json
from django.utils.deprecation import MiddlewareMixin

logger = logging.getLogger('api')


class RequestLoggingMiddleware(MiddlewareMixin):
    """
    Middleware to log all API requests for monitoring and debugging.
    """
    
    def process_request(self, request):
        """Log incoming request details."""
        request.start_time = time.time()
        
        # Only log API requests
        if request.path.startswith('/api/'):
            logger.info(
                f"REQUEST: {request.method} {request.path} | "
                f"User: {request.user if request.user.is_authenticated else 'Anonymous'} | "
                f"IP: {self.get_client_ip(request)}"
            )
    
    def process_response(self, request, response):
        """Log response details including timing."""
        if hasattr(request, 'start_time') and request.path.startswith('/api/'):
            duration = time.time() - request.start_time
            
            log_message = (
                f"RESPONSE: {request.method} {request.path} | "
                f"Status: {response.status_code} | "
                f"Duration: {duration:.3f}s"
            )
            
            if response.status_code >= 400:
                logger.warning(log_message)
            else:
                logger.info(log_message)
        
        return response
    
    def process_exception(self, request, exception):
        """Log exceptions that occur during request processing."""
        if request.path.startswith('/api/'):
            logger.error(
                f"EXCEPTION: {request.method} {request.path} | "
                f"Error: {type(exception).__name__}: {str(exception)} | "
                f"User: {request.user if request.user.is_authenticated else 'Anonymous'}",
                exc_info=True
            )
        return None
    
    @staticmethod
    def get_client_ip(request):
        """Extract client IP address from request."""
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            return x_forwarded_for.split(',')[0].strip()
        return request.META.get('REMOTE_ADDR', 'Unknown')

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
from django.db import connection
from django.core.cache import cache
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from django.http import HttpResponse
import time

request_count = Counter(
    'http_requests_total',
    'Total HTTP requests',
    ['method', 'endpoint', 'status']
)

request_duration = Histogram(
    'http_request_duration_seconds',
    'HTTP request duration in seconds',
    ['method', 'endpoint']
)


@api_view(['GET'])
@permission_classes([AllowAny])
def healthz(request):
    return Response({
        "status": "healthy",
        "service": "django-microservice",
        "timestamp": time.time()
    }, status=status.HTTP_200_OK)


@api_view(['GET'])
@permission_classes([AllowAny])
def readyz(request):
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            cursor.fetchone()

        db_status = "connected"
        is_ready = True
        status_code = status.HTTP_200_OK
    except Exception as e:
        db_status = f"error: {str(e)}"
        is_ready = False
        status_code = status.HTTP_503_SERVICE_UNAVAILABLE

    return Response({
        "status": "ready" if is_ready else "not_ready",
        "database": db_status,
        "timestamp": time.time()
    }, status=status_code)


@api_view(['GET'])
@permission_classes([AllowAny])
def metrics(request):
    metrics_data = generate_latest()
    return HttpResponse(metrics_data, content_type=CONTENT_TYPE_LATEST)

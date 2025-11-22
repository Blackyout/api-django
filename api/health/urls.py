from django.urls import path
from .views import healthz, readyz, metrics

urlpatterns = [
    path('', healthz, name='healthz'),
    path('', readyz, name='readyz'),
    path('', metrics, name='metrics'),
]

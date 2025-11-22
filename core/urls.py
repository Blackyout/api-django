from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/persons/', include('api.persons.urls')),
    path('api/v1/products/', include('api.products.urls')),
    path('api/v1/auth/', include('api.auth.urls')),
    path('healthz', include('api.health.urls')),
    path('readyz', include('api.health.urls')),
    path('metrics', include('api.health.urls')),
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
]

from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import Product
from .serializers import ProductSerializer
from .filters import ProductFilter
import logging

logger = logging.getLogger(__name__)


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.select_related('owner').all()
    serializer_class = ProductSerializer
    filterset_class = ProductFilter
    search_fields = ['name', 'sku']
    ordering_fields = ['price', 'created_at']
    ordering = ['-created_at']

    def create(self, request, *args, **kwargs):
        logger.info("Creating new product", extra={"action": "create_product", "data": request.data})
        return super().create(request, *args, **kwargs)

    def update(self, request, *args, **kwargs):
        logger.info("Updating product", extra={"action": "update_product", "id": kwargs.get('pk')})
        return super().update(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        logger.info("Deleting product", extra={"action": "delete_product", "id": kwargs.get('pk')})
        return super().destroy(request, *args, **kwargs)

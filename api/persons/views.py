from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import Person
from .serializers import PersonSerializer
from .filters import PersonFilter
import logging

logger = logging.getLogger(__name__)


class PersonViewSet(viewsets.ModelViewSet):
    queryset = Person.objects.all()
    serializer_class = PersonSerializer
    filterset_class = PersonFilter
    search_fields = ['email', 'last_name', 'first_name']
    ordering_fields = ['created_at']
    ordering = ['-created_at']

    def create(self, request, *args, **kwargs):
        logger.info("Creating new person", extra={"action": "create_person", "data": request.data})
        return super().create(request, *args, **kwargs)

    def update(self, request, *args, **kwargs):
        logger.info("Updating person", extra={"action": "update_person", "id": kwargs.get('pk')})
        return super().update(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        logger.info("Deleting person", extra={"action": "delete_person", "id": kwargs.get('pk')})
        return super().destroy(request, *args, **kwargs)

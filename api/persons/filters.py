import django_filters
from .models import Person


class PersonFilter(django_filters.FilterSet):
    email = django_filters.CharFilter(lookup_expr='icontains')
    last_name = django_filters.CharFilter(lookup_expr='icontains')
    ordering = django_filters.OrderingFilter(
        fields=(
            ('created_at', 'created_at'),
        )
    )

    class Meta:
        model = Person
        fields = ['email', 'last_name']

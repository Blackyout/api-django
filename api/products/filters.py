import django_filters
from .models import Product


class ProductFilter(django_filters.FilterSet):
    sku = django_filters.CharFilter(lookup_expr='iexact')
    price_min = django_filters.NumberFilter(field_name='price', lookup_expr='gte')
    price_max = django_filters.NumberFilter(field_name='price', lookup_expr='lte')
    q = django_filters.CharFilter(field_name='name', lookup_expr='icontains')
    ordering = django_filters.OrderingFilter(
        fields=(
            ('price', 'price'),
            ('created_at', 'created_at'),
        )
    )

    class Meta:
        model = Product
        fields = ['sku', 'price_min', 'price_max', 'q']

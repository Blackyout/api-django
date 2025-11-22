from django.contrib import admin
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'sku', 'price', 'owner', 'created_at']
    list_filter = ['created_at', 'owner']
    search_fields = ['name', 'sku']
    readonly_fields = ['id', 'created_at']
    ordering = ['-created_at']
    raw_id_fields = ['owner']

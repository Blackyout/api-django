from rest_framework import serializers
from .models import Product
from api.persons.serializers import PersonSerializer


class ProductSerializer(serializers.ModelSerializer):
    owner_detail = PersonSerializer(source='owner', read_only=True)

    class Meta:
        model = Product
        fields = ['id', 'name', 'sku', 'price', 'owner', 'owner_detail', 'created_at']
        read_only_fields = ['id', 'created_at']

    def validate_name(self, value):
        if not value or len(value) < 1 or len(value) > 150:
            raise serializers.ValidationError("Name must be between 1 and 150 characters")
        return value

    def validate_sku(self, value):
        if not value or len(value) < 3 or len(value) > 50:
            raise serializers.ValidationError("SKU must be between 3 and 50 characters")
        return value

    def validate_price(self, value):
        if value < 0:
            raise serializers.ValidationError("Price must be greater than or equal to 0")
        return value

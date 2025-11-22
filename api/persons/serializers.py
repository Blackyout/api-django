from rest_framework import serializers
from .models import Person


class PersonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Person
        fields = ['id', 'first_name', 'last_name', 'email', 'created_at']
        read_only_fields = ['id', 'created_at']

    def validate_first_name(self, value):
        if not value or len(value) < 1 or len(value) > 100:
            raise serializers.ValidationError("First name must be between 1 and 100 characters")
        return value

    def validate_last_name(self, value):
        if not value or len(value) < 1 or len(value) > 100:
            raise serializers.ValidationError("Last name must be between 1 and 100 characters")
        return value

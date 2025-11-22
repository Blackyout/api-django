import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings.dev')
django.setup()

from django.contrib.auth.models import User
from api.persons.models import Person
from api.products.models import Product
from decimal import Decimal


def create_sample_data():
    print("Creating sample data...")

    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='admin123'
        )
        print("Created admin user (username: admin, password: admin123)")

    person1, _ = Person.objects.get_or_create(
        email='john.doe@example.com',
        defaults={
            'first_name': 'John',
            'last_name': 'Doe'
        }
    )
    print(f"Created/Updated person: {person1}")

    person2, _ = Person.objects.get_or_create(
        email='jane.smith@example.com',
        defaults={
            'first_name': 'Jane',
            'last_name': 'Smith'
        }
    )
    print(f"Created/Updated person: {person2}")

    Product.objects.get_or_create(
        sku='LAP-001',
        defaults={
            'name': 'Laptop Pro 15',
            'price': Decimal('1299.99'),
            'owner': person1
        }
    )
    print("Created/Updated product: Laptop Pro 15")

    Product.objects.get_or_create(
        sku='MOU-001',
        defaults={
            'name': 'Wireless Mouse',
            'price': Decimal('29.99'),
            'owner': person2
        }
    )
    print("Created/Updated product: Wireless Mouse")

    Product.objects.get_or_create(
        sku='KEY-001',
        defaults={
            'name': 'Mechanical Keyboard',
            'price': Decimal('149.99'),
            'owner': person1
        }
    )
    print("Created/Updated product: Mechanical Keyboard")

    print("\nSample data created successfully!")
    print("\nYou can now:")
    print("- Login to admin: http://localhost:8000/admin/ (admin/admin123)")
    print("- View API: http://localhost:8000/api/v1/persons/")
    print("- View API Docs: http://localhost:8000/api/docs/")


if __name__ == '__main__':
    create_sample_data()

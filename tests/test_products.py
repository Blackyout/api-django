import pytest
from decimal import Decimal
from rest_framework import status
from api.products.models import Product
from api.persons.models import Person


@pytest.mark.django_db
class TestProductAPI:
    def test_create_product(self, api_client):
        data = {
            'name': 'Laptop',
            'sku': 'LAP-001',
            'price': '999.99'
        }
        response = api_client.post('/api/v1/products/', data)
        assert response.status_code == status.HTTP_201_CREATED
        assert response.data['name'] == 'Laptop'
        assert Decimal(response.data['price']) == Decimal('999.99')

    def test_list_products(self, api_client):
        Product.objects.create(
            name='Mouse',
            sku='MOU-001',
            price=Decimal('29.99')
        )
        response = api_client.get('/api/v1/products/')
        assert response.status_code == status.HTTP_200_OK
        assert len(response.data['results']) == 1

    def test_get_product(self, api_client):
        product = Product.objects.create(
            name='Keyboard',
            sku='KEY-001',
            price=Decimal('79.99')
        )
        response = api_client.get(f'/api/v1/products/{product.id}/')
        assert response.status_code == status.HTTP_200_OK
        assert response.data['sku'] == 'KEY-001'

    def test_update_product(self, api_client):
        product = Product.objects.create(
            name='Monitor',
            sku='MON-001',
            price=Decimal('299.99')
        )
        data = {'price': '349.99'}
        response = api_client.patch(f'/api/v1/products/{product.id}/', data)
        assert response.status_code == status.HTTP_200_OK
        assert Decimal(response.data['price']) == Decimal('349.99')

    def test_delete_product(self, api_client):
        product = Product.objects.create(
            name='Headphones',
            sku='HEAD-001',
            price=Decimal('149.99')
        )
        response = api_client.delete(f'/api/v1/products/{product.id}/')
        assert response.status_code == status.HTTP_204_NO_CONTENT
        assert not Product.objects.filter(id=product.id).exists()

    def test_filter_by_sku(self, api_client):
        Product.objects.create(
            name='Webcam',
            sku='WEB-001',
            price=Decimal('89.99')
        )
        response = api_client.get('/api/v1/products/?sku=WEB-001')
        assert response.status_code == status.HTTP_200_OK
        assert len(response.data['results']) == 1

    def test_filter_by_price_range(self, api_client):
        Product.objects.create(name='Item1', sku='IT1', price=Decimal('50.00'))
        Product.objects.create(name='Item2', sku='IT2', price=Decimal('150.00'))
        Product.objects.create(name='Item3', sku='IT3', price=Decimal('250.00'))

        response = api_client.get('/api/v1/products/?price_min=100&price_max=200')
        assert response.status_code == status.HTTP_200_OK
        assert len(response.data['results']) == 1

    def test_search_by_name(self, api_client):
        Product.objects.create(name='Gaming Mouse', sku='GM1', price=Decimal('59.99'))
        response = api_client.get('/api/v1/products/?q=Gaming')
        assert response.status_code == status.HTTP_200_OK
        assert len(response.data['results']) == 1

    def test_product_with_owner(self, api_client):
        person = Person.objects.create(
            first_name='Owner',
            last_name='Test',
            email='owner@example.com'
        )
        data = {
            'name': 'Product',
            'sku': 'PRO-001',
            'price': '99.99',
            'owner': str(person.id)
        }
        response = api_client.post('/api/v1/products/', data)
        assert response.status_code == status.HTTP_201_CREATED
        assert response.data['owner'] == str(person.id)

    def test_unique_sku_constraint(self, api_client):
        Product.objects.create(
            name='Product1',
            sku='DUP-SKU',
            price=Decimal('10.00')
        )
        data = {
            'name': 'Product2',
            'sku': 'DUP-SKU',
            'price': '20.00'
        }
        response = api_client.post('/api/v1/products/', data)
        assert response.status_code == status.HTTP_400_BAD_REQUEST

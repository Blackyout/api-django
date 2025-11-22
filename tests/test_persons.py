import pytest
from rest_framework import status
from api.persons.models import Person


@pytest.mark.django_db
class TestPersonAPI:
    def test_create_person(self, api_client):
        data = {
            'first_name': 'John',
            'last_name': 'Doe',
            'email': 'john.doe@example.com'
        }
        response = api_client.post('/api/v1/persons/', data)
        assert response.status_code == status.HTTP_201_CREATED
        assert response.data['first_name'] == 'John'
        assert response.data['email'] == 'john.doe@example.com'

    def test_list_persons(self, api_client):
        Person.objects.create(
            first_name='Jane',
            last_name='Smith',
            email='jane.smith@example.com'
        )
        response = api_client.get('/api/v1/persons/')
        assert response.status_code == status.HTTP_200_OK
        assert len(response.data['results']) == 1

    def test_get_person(self, api_client):
        person = Person.objects.create(
            first_name='Alice',
            last_name='Johnson',
            email='alice.johnson@example.com'
        )
        response = api_client.get(f'/api/v1/persons/{person.id}/')
        assert response.status_code == status.HTTP_200_OK
        assert response.data['email'] == 'alice.johnson@example.com'

    def test_update_person(self, api_client):
        person = Person.objects.create(
            first_name='Bob',
            last_name='Brown',
            email='bob.brown@example.com'
        )
        data = {'first_name': 'Robert'}
        response = api_client.patch(f'/api/v1/persons/{person.id}/', data)
        assert response.status_code == status.HTTP_200_OK
        assert response.data['first_name'] == 'Robert'

    def test_delete_person(self, api_client):
        person = Person.objects.create(
            first_name='Charlie',
            last_name='Davis',
            email='charlie.davis@example.com'
        )
        response = api_client.delete(f'/api/v1/persons/{person.id}/')
        assert response.status_code == status.HTTP_204_NO_CONTENT
        assert not Person.objects.filter(id=person.id).exists()

    def test_filter_by_email(self, api_client):
        Person.objects.create(
            first_name='Test',
            last_name='User',
            email='test@example.com'
        )
        response = api_client.get('/api/v1/persons/?email=test@')
        assert response.status_code == status.HTTP_200_OK
        assert len(response.data['results']) == 1

    def test_unique_email_constraint(self, api_client):
        Person.objects.create(
            first_name='First',
            last_name='Person',
            email='duplicate@example.com'
        )
        data = {
            'first_name': 'Second',
            'last_name': 'Person',
            'email': 'duplicate@example.com'
        }
        response = api_client.post('/api/v1/persons/', data)
        assert response.status_code == status.HTTP_400_BAD_REQUEST

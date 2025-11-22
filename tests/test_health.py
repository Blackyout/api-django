import pytest
from rest_framework import status


@pytest.mark.django_db
class TestHealthEndpoints:
    def test_healthz(self, api_client):
        response = api_client.get('/healthz')
        assert response.status_code == status.HTTP_200_OK
        assert response.data['status'] == 'healthy'
        assert 'timestamp' in response.data

    def test_readyz(self, api_client):
        response = api_client.get('/readyz')
        assert response.status_code == status.HTTP_200_OK
        assert response.data['status'] == 'ready'
        assert 'database' in response.data
        assert 'timestamp' in response.data

    def test_metrics(self, api_client):
        response = api_client.get('/metrics')
        assert response.status_code == status.HTTP_200_OK

.PHONY: build up down logs test fmt lint load-data migrate shell clean init-data superuser

build:
	docker-compose build

up:
	docker-compose up -d
	@echo "Waiting for services to be ready..."
	@sleep 5
	docker-compose exec web python manage.py migrate
	@echo "Services are up! API available at http://localhost:8000"
	@echo "API Docs at http://localhost:8000/api/docs/"

down:
	docker-compose down

logs:
	docker-compose logs -f web

migrate:
	docker-compose exec web python manage.py makemigrations
	docker-compose exec web python manage.py migrate

shell:
	docker-compose exec web python manage.py shell

test:
	docker-compose exec web pytest --cov=api --cov-report=term-missing --cov-report=html

fmt:
	black .
	ruff check --fix .

lint:
	ruff check .
	black --check .

load-data:
	docker-compose exec web python manage.py loaddata fixtures/initial_data.json

init-data:
	docker-compose exec web python scripts/init_data.py

superuser:
	docker-compose exec web python manage.py createsuperuser

clean:
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null || true
	rm -rf .pytest_cache .coverage htmlcov/ .ruff_cache/

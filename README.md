# Django Microservice - Production-Ready REST API

A production-ready Django microservice with Django REST Framework for managing Persons and Products, featuring JWT authentication, comprehensive testing, Docker deployment, and observability.

## Features

- **RESTful API** for Person and Product management
- **JWT Authentication** with Simple JWT
- **Pagination, Filtering & Search** capabilities
- **PostgreSQL Database** with Supabase support
- **Health Checks** (`/healthz`, `/readyz`) and Prometheus metrics
- **OpenAPI/Swagger Documentation** auto-generated
- **Structured JSON Logging** with configurable levels
- **Docker & docker-compose** for containerization
- **pytest Tests** with 65%+ code coverage
- **Code Quality** with ruff + black
- **Production Security** headers and best practices

## Tech Stack

- Python 3.11+
- Django 5.0+
- Django REST Framework 3.14+
- PostgreSQL (Supabase)
- Docker & docker-compose
- Gunicorn (WSGI server)
- pytest for testing
- ruff & black for code quality

## API Endpoints

### Persons
- `POST /api/v1/persons/` - Create person
- `GET /api/v1/persons/` - List persons (with pagination, filters)
- `GET /api/v1/persons/{id}/` - Get person details
- `PUT/PATCH /api/v1/persons/{id}/` - Update person
- `DELETE /api/v1/persons/{id}/` - Delete person

**Filters**: `email`, `last_name`, `ordering=created_at`

### Products
- `POST /api/v1/products/` - Create product
- `GET /api/v1/products/` - List products (with pagination, filters)
- `GET /api/v1/products/{id}/` - Get product details
- `PUT/PATCH /api/v1/products/{id}/` - Update product
- `DELETE /api/v1/products/{id}/` - Delete product

**Filters**: `sku`, `price_min`, `price_max`, `q` (search by name), `ordering=price,created_at`

### Authentication
- `POST /api/v1/auth/login/` - Obtain JWT token
- `POST /api/v1/auth/refresh/` - Refresh JWT token
- `POST /api/v1/auth/verify/` - Verify JWT token

### Health & Monitoring
- `GET /healthz` - Health check (app status)
- `GET /readyz` - Readiness check (database connectivity)
- `GET /metrics` - Prometheus metrics

### Documentation
- `GET /api/docs/` - Swagger UI
- `GET /api/redoc/` - ReDoc UI
- `GET /api/schema/` - OpenAPI schema

## Quick Start

### Prerequisites
- Docker & docker-compose
- Make (optional, for convenience commands)

### 1. Clone and Setup

```bash
# Clone the repository
git clone <repository-url>
cd django-microservice

# Copy environment variables
cp .env.example .env

# Edit .env with your settings
nano .env
```

### 2. Build and Run

```bash
# Using Make (recommended)
make build
make up

# Or using docker-compose directly
docker-compose build
docker-compose up -d
docker-compose exec web python manage.py migrate
```

The API will be available at:
- API: http://localhost:8000
- Swagger Docs: http://localhost:8000/api/docs/
- Admin: http://localhost:8000/admin/

### 3. Create Superuser

```bash
docker-compose exec web python manage.py createsuperuser
```

## Development

### Local Setup (without Docker)

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up database (update .env with your local PostgreSQL)
python manage.py migrate

# Run development server
python manage.py runserver
```

### Running Tests

```bash
# Run all tests with coverage
make test

# Or directly with pytest
docker-compose exec web pytest --cov=api --cov-report=term-missing
```

### Code Quality

```bash
# Format code
make fmt

# Lint code
make lint

# Install pre-commit hooks
pre-commit install
```

## Environment Variables

Key environment variables (see `.env.example`):

```env
DJANGO_SETTINGS_MODULE=core.settings.dev
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=*
DATABASE_URL=postgres://user:pass@host:port/db
CORS_ALLOWED_ORIGINS=http://localhost:3000
JWT_ACCESS_TTL_MIN=60
LOG_LEVEL=INFO
```

## Project Structure

```
.
├── api/
│   ├── persons/          # Person app (models, views, serializers)
│   ├── products/         # Product app (models, views, serializers)
│   ├── auth/             # JWT authentication
│   └── health/           # Health checks & metrics
├── core/
│   ├── settings/
│   │   ├── base.py       # Base settings
│   │   ├── dev.py        # Development settings
│   │   └── prod.py       # Production settings
│   ├── urls.py
│   └── wsgi.py
├── tests/                # Test suite
├── docker-compose.yml    # Docker compose configuration
├── Dockerfile            # Multi-stage production Dockerfile
├── Makefile              # Common operations
├── requirements.txt      # Python dependencies
└── manage.py             # Django management script
```

## Production Deployment

### Security Features
- HTTPS enforcement (SECURE_SSL_REDIRECT)
- Secure cookies (SESSION_COOKIE_SECURE, CSRF_COOKIE_SECURE)
- HSTS headers
- XSS protection
- Content type nosniff
- Configurable CORS
- Non-root Docker user

### Deployment Steps

1. Set production environment variables:
```env
DJANGO_SETTINGS_MODULE=core.settings.prod
DEBUG=False
ALLOWED_HOSTS=yourdomain.com
SECRET_KEY=generate-strong-secret-key
```

2. Build and deploy:
```bash
docker-compose -f docker-compose.prod.yml up -d
```

3. Run migrations:
```bash
docker-compose exec web python manage.py migrate
```

4. Collect static files:
```bash
docker-compose exec web python manage.py collectstatic --noinput
```

## API Usage Examples

### Create a Person
```bash
curl -X POST http://localhost:8000/api/v1/persons/ \
  -H "Content-Type: application/json" \
  -d '{
    "first_name": "John",
    "last_name": "Doe",
    "email": "john.doe@example.com"
  }'
```

### List Persons with Filters
```bash
curl http://localhost:8000/api/v1/persons/?email=john&ordering=-created_at
```

### Create a Product
```bash
curl -X POST http://localhost:8000/api/v1/products/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Laptop",
    "sku": "LAP-001",
    "price": "999.99"
  }'
```

### List Products with Price Filter
```bash
curl http://localhost:8000/api/v1/products/?price_min=500&price_max=1500
```

### Obtain JWT Token
```bash
curl -X POST http://localhost:8000/api/v1/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "admin",
    "password": "your-password"
  }'
```

### Use JWT Token
```bash
curl http://localhost:8000/api/v1/persons/ \
  -H "Authorization: Bearer your-jwt-token"
```

## Makefile Commands

- `make build` - Build Docker images
- `make up` - Start services
- `make down` - Stop services
- `make logs` - View logs
- `make test` - Run tests with coverage
- `make fmt` - Format code with black
- `make lint` - Lint code with ruff
- `make migrate` - Run database migrations
- `make shell` - Open Django shell
- `make clean` - Clean Python cache files

## Models

### Person
- `id` (UUID, primary key)
- `first_name` (String, 1-100 chars)
- `last_name` (String, 1-100 chars)
- `email` (Email, unique)
- `created_at` (DateTime, auto)

### Product
- `id` (UUID, primary key)
- `name` (String, 1-150 chars)
- `sku` (String, 3-50 chars, unique)
- `price` (Decimal, ≥ 0, 2 decimals)
- `owner` (FK to Person, optional)
- `created_at` (DateTime, auto)

## Monitoring

### Prometheus Metrics
Access metrics at `/metrics` endpoint:
- HTTP request count by method, endpoint, status
- HTTP request duration histogram

### Structured Logging
Logs are output in JSON format with:
- Timestamp
- Log level
- Logger name
- Message
- Contextual data

Configure log level with `LOG_LEVEL` environment variable.

## Testing

Test coverage includes:
- CRUD operations for Person and Product
- Filtering and search functionality
- Validation and constraints
- Health checks
- Authentication endpoints

Run tests with:
```bash
pytest --cov=api --cov-report=html
```

View HTML coverage report:
```bash
open htmlcov/index.html
```

## License

MIT License

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests and linting
5. Submit a pull request
"# api-django" 

# Quick Start Guide

## Prerequisites
- Docker
- docker-compose
- Make (optional)

## 1. Initial Setup

```bash
# Clone the repository
git clone <repository-url>
cd django-microservice

# Copy environment configuration
cp .env.example .env
```

## 2. Start the Application

```bash
# Build and start all services
make build
make up

# Or using docker-compose directly
docker-compose build
docker-compose up -d
docker-compose exec web python manage.py migrate
```

Wait a few seconds for the database to be ready. The API will be available at:
- **API Base**: http://localhost:8000
- **Swagger Docs**: http://localhost:8000/api/docs/
- **ReDoc**: http://localhost:8000/api/redoc/
- **Admin Panel**: http://localhost:8000/admin/

## 3. Load Sample Data

```bash
# Create admin user and sample data
make init-data

# This creates:
# - Admin user (username: admin, password: admin123)
# - 2 sample persons
# - 3 sample products
```

## 4. Test the API

### Health Checks
```bash
# Check application health
curl http://localhost:8000/healthz

# Check database connectivity
curl http://localhost:8000/readyz

# Check metrics
curl http://localhost:8000/metrics
```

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

### List Persons
```bash
curl http://localhost:8000/api/v1/persons/
```

### List Persons with Filters
```bash
curl "http://localhost:8000/api/v1/persons/?email=john&ordering=-created_at"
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
curl "http://localhost:8000/api/v1/products/?price_min=500&price_max=1500"
```

## 5. Authentication

### Obtain JWT Token
```bash
# First create a user via admin or init-data script
# Then get a token:
curl -X POST http://localhost:8000/api/v1/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "admin",
    "password": "admin123"
  }'
```

### Use JWT Token
```bash
# Copy the access token from the response
curl http://localhost:8000/api/v1/persons/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN_HERE"
```

## 6. Admin Panel

Access the Django admin panel at http://localhost:8000/admin/

**Default credentials** (if you used `make init-data`):
- Username: `admin`
- Password: `admin123`

## 7. View Logs

```bash
# Follow logs in real-time
make logs

# Or with docker-compose
docker-compose logs -f web
```

## 8. Run Tests

```bash
# Run all tests with coverage
make test

# View HTML coverage report (generated in htmlcov/)
# Open htmlcov/index.html in your browser
```

## 9. Code Quality

```bash
# Format code
make fmt

# Lint code
make lint
```

## 10. Stop the Application

```bash
# Stop services
make down

# Or with docker-compose
docker-compose down
```

## Common Commands

```bash
make build       # Build Docker images
make up          # Start services
make down        # Stop services
make logs        # View logs
make test        # Run tests
make migrate     # Run database migrations
make shell       # Open Django shell
make init-data   # Load sample data
make superuser   # Create superuser
make clean       # Clean cache files
```

## API Endpoints Summary

### Persons
- `POST /api/v1/persons/` - Create
- `GET /api/v1/persons/` - List (filters: email, last_name)
- `GET /api/v1/persons/{id}/` - Retrieve
- `PUT/PATCH /api/v1/persons/{id}/` - Update
- `DELETE /api/v1/persons/{id}/` - Delete

### Products
- `POST /api/v1/products/` - Create
- `GET /api/v1/products/` - List (filters: sku, price_min, price_max, q)
- `GET /api/v1/products/{id}/` - Retrieve
- `PUT/PATCH /api/v1/products/{id}/` - Update
- `DELETE /api/v1/products/{id}/` - Delete

### Auth
- `POST /api/v1/auth/login/` - Login
- `POST /api/v1/auth/refresh/` - Refresh token
- `POST /api/v1/auth/verify/` - Verify token

### Health & Metrics
- `GET /healthz` - Health check
- `GET /readyz` - Readiness check
- `GET /metrics` - Prometheus metrics

### Documentation
- `GET /api/docs/` - Swagger UI
- `GET /api/redoc/` - ReDoc UI
- `GET /api/schema/` - OpenAPI Schema

## Troubleshooting

### Database Connection Issues
```bash
# Check if database is running
docker-compose ps

# Restart services
docker-compose restart
```

### Port Already in Use
```bash
# Check what's using port 8000
lsof -i :8000

# Or change the port in docker-compose.yml
```

### Permission Issues
```bash
# Ensure proper permissions
chmod +x manage.py
```

## Next Steps

1. Read the full [README.md](README.md) for detailed documentation
2. Check [FEATURES.md](FEATURES.md) for complete feature list
3. Explore the API using Swagger UI at http://localhost:8000/api/docs/
4. Review the code structure and customize as needed
5. Set up proper environment variables for production

## Production Deployment

For production deployment, see the "Production Deployment" section in [README.md](README.md).

Key changes needed:
1. Set `DJANGO_SETTINGS_MODULE=core.settings.prod`
2. Set `DEBUG=False`
3. Configure `ALLOWED_HOSTS`
4. Generate strong `SECRET_KEY`
5. Use production database
6. Set up HTTPS/SSL

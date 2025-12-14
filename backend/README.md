# Backend - Django REST API

Django REST Framework backend with Firebase Authentication, Email system, and Push Notifications.

## 🚀 Quick Start

### Prerequisites
- [Docker](https://docs.docker.com/get-docker/) and Docker Compose
- [Make](https://www.gnu.org/software/make/)

### 1. Configure Environment

```bash
# From project root
cp .env.backend.template .env.backend
```

Edit `.env.backend` and configure:
- `SECRET_KEY` - Generate with: `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"`
- `FIREBASE_CREDENTIALS_PATH` - Path to Firebase service account JSON (see Firebase Setup below)

### 2. Start Services

```bash
make build
make up
```

### 3. Create Superuser

```bash
make createsuperuser
```

Access the admin at http://localhost:8000/admin

## 🔥 Firebase Setup (Backend)

The backend needs a Firebase service account to verify ID tokens from the mobile app.

### 1. Get Service Account Key

1. Go to [Firebase Console](https://console.firebase.google.com)
2. Select your project
3. Go to **Project Settings** → **Service Accounts**
4. Click **Generate New Private Key**
5. Save the JSON file (e.g., `firebase-service-account.json`)

### 2. Configure Backend

```bash
# Option 1: Place in backend folder and set path
FIREBASE_CREDENTIALS_PATH=/app/firebase-service-account.json

# Option 2: Use absolute path on host (for development)
FIREBASE_CREDENTIALS_PATH=/path/to/firebase-service-account.json
```

> ⚠️ **Security**: Never commit the service account JSON to version control!

## 📋 Available Commands

### Docker

| Command | Description |
|---------|-------------|
| `make build` | Build docker containers |
| `make up` | Start all services (foreground) |
| `make up-d` | Start all services (background) |
| `make down` | Stop all services |
| `make restart` | Restart all services |
| `make logs` | View logs from all services |
| `make logs-api` | View logs from API service only |

### Django

| Command | Description |
|---------|-------------|
| `make shell` | Open Django shell |
| `make bash` | Open bash shell in API container |
| `make migrate` | Run database migrations |
| `make makemigrations` | Create new migrations |
| `make createsuperuser` | Create a superuser |
| `make collectstatic` | Collect static files |

### Database

| Command | Description |
|---------|-------------|
| `make db-shell` | Open PostgreSQL shell |

### Testing & Code Quality

| Command | Description |
|---------|-------------|
| `make test` | Run pytest test suite |
| `make test-v` | Run pytest with verbose output |
| `make lint` | Run ruff linter |
| `make lint-fix` | Run ruff linter with auto-fix |
| `make format` | Run ruff formatter |
| `make check` | Run all quality checks |

### Dependencies

| Command | Description |
|---------|-------------|
| `make install` | Install/sync dependencies |
| `make add pkg=<name>` | Add a new dependency |
| `make add-dev pkg=<name>` | Add a new dev dependency |

## 🔧 Environment Variables

### Core Django Settings

| Variable | Description | Default |
|----------|-------------|---------|
| `DEBUG` | Enable debug mode (`1` for dev) | `0` |
| `SECRET_KEY` | Django secret key | Auto-generated |
| `ALLOWED_HOSTS` | Comma-separated allowed hosts | `localhost,api` |
| `CSRF_TRUSTED_ORIGINS` | Comma-separated trusted origins | - |

### Database

| Variable | Description | Default |
|----------|-------------|---------|
| `DATABASE_HOST` | PostgreSQL host | `db` |
| `DATABASE_PORT` | PostgreSQL port | `5432` |
| `DATABASE_NAME` | Database name | `db` |
| `DATABASE_USER` | Database user | `postgres` |
| `DATABASE_PASSWORD` | Database password | - |

### Firebase

| Variable | Description | Required |
|----------|-------------|----------|
| `FIREBASE_CREDENTIALS_PATH` | Path to service account JSON | Yes |

### Email

| Variable | Description | Default |
|----------|-------------|---------|
| `EMAIL_BACKEND` | Email backend class | Console backend |
| `EMAIL_HOST` | SMTP host | `localhost` |
| `EMAIL_PORT` | SMTP port | `587` |
| `EMAIL_HOST_USER` | SMTP username | - |
| `EMAIL_HOST_PASSWORD` | SMTP password | - |
| `DEFAULT_FROM_EMAIL` | Default sender email | `noreply@example.com` |

### S3 Storage (Optional)

| Variable | Description |
|----------|-------------|
| `USE_S3_STORAGE` | Enable S3 storage (`1` to enable) |
| `AWS_S3_ENDPOINT_URL` | S3 endpoint URL |
| `AWS_ACCESS_KEY_ID` | S3 access key |
| `AWS_SECRET_ACCESS_KEY` | S3 secret key |
| `AWS_STORAGE_BUCKET_NAME` | S3 bucket name |

## 📚 API Documentation

Once the server is running:

- **Swagger UI**: http://localhost:8000/api/schema/swagger-ui/
- **OpenAPI Schema**: http://localhost:8000/api/schema/

## 🏗️ Project Structure

```
backend/
├── api/                    # User management & authentication
│   ├── admin/              # Admin configuration
│   ├── management/         # Management commands
│   ├── migrations/         # Database migrations
│   ├── tests/              # Test suite
│   ├── api.py              # API views
│   ├── authentication.py   # Firebase auth backend
│   ├── models.py           # User & Profile models
│   ├── serializers.py      # DRF serializers
│   └── urls.py             # URL routing
├── core/                   # Django project settings
│   ├── settings.py         # Project settings
│   ├── urls.py             # Root URL configuration
│   └── storage_backends.py # S3 storage configuration
├── emails/                 # Email service
│   ├── models.py           # EmailLog model
│   ├── services.py         # Email sending service
│   └── templates/          # Email templates
├── notifications/          # Push notifications
│   ├── models.py           # PushToken & NotificationLog
│   ├── services.py         # Expo Push service
│   └── api.py              # Notification endpoints
├── static/                 # Static files
├── Dockerfile              # Development Docker image
├── Dockerfile.prod         # Production Docker image
└── pyproject.toml          # Python dependencies
```

## 🚢 Production Deployment

### Using Docker

```bash
# Copy production environment template
cp .env.production.template .env.backend

# Configure production settings
# - Set DEBUG=0
# - Set strong SECRET_KEY
# - Configure ALLOWED_HOSTS
# - Set up database credentials
# - Configure S3 storage (optional)

# Build and start production containers
make build-prod
make up-prod-d

# Run migrations
make migrate-prod

# Collect static files
make collectstatic-prod

# Create superuser
make createsuperuser-prod
```

## 🔒 Security Checklist

- [ ] Set `DEBUG=0` in production
- [ ] Use strong `SECRET_KEY`
- [ ] Configure `ALLOWED_HOSTS` properly
- [ ] Set up HTTPS (via reverse proxy)
- [ ] Never commit Firebase service account JSON
- [ ] Use environment variables for secrets
- [ ] Enable CSRF protection
- [ ] Configure CORS if needed

## 📄 License

MIT License

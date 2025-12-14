# Django Expo Template

A full-stack template for building mobile applications with **Django REST Framework** backend and **Expo React Native** frontend, featuring Firebase Authentication and Push Notifications.

## 🚀 Features

### Backend (Django)
- **Firebase Authentication** - Verify Firebase ID tokens from mobile app
- **Email System** - Transactional emails with tracking and staging support
- **Push Notifications** - Expo Push Notification service integration
- **Modern Admin** - Django Unfold admin theme
- **API Documentation** - OpenAPI/Swagger via drf-spectacular
- **Docker Ready** - Development and production Docker configurations

### Mobile App (Expo)
- **Firebase Auth** - Email/password and Google OAuth sign-in
- **Push Notifications** - Expo Push Notifications with backend integration
- **Type-Safe API Client** - Auto-generated TypeScript client from OpenAPI schema
- **File-based Routing** - Expo Router for navigation
- **Development Builds** - EAS Build for custom native code

## 📁 Project Structure

```
├── backend/                 # Django REST API
│   ├── api/                 # User management & authentication
│   ├── emails/              # Email service with tracking
│   ├── notifications/       # Push notification service
│   └── core/                # Django settings & configuration
├── mobile-app/              # Expo React Native app
│   ├── app/                 # File-based routes
│   ├── src/
│   │   ├── api/             # Generated API client
│   │   ├── context/         # Auth & Notifications contexts
│   │   └── services/        # Firebase auth service
│   └── assets/              # Images and icons
├── docker-compose.yaml      # Development services
├── Makefile                 # Development commands
└── README.md                # This file
```

## 🛠️ Quick Start

### Prerequisites
- [Docker](https://docs.docker.com/get-docker/) and Docker Compose
- [Node.js](https://nodejs.org/) 18+ and npm
- [Expo CLI](https://docs.expo.dev/get-started/installation/)
- [EAS CLI](https://docs.expo.dev/eas/) for builds

### 1. Clone and Setup

```bash
git clone <your-repo-url>
cd django-expo-template
```

### 2. Backend Setup

```bash
# Copy environment template
cp .env.backend.template .env.backend

# Start services
make build
make up

# Create superuser (in another terminal)
make createsuperuser
```

Backend will be available at http://localhost:8000

### 3. Mobile App Setup

```bash
cd mobile-app
npm install
```

See [mobile-app/README.md](mobile-app/README.md) for Firebase and Expo setup instructions.

## 📖 Documentation

| Document | Description |
|----------|-------------|
| [Backend README](backend/README.md) | Backend setup, API docs, deployment |
| [Mobile App README](mobile-app/README.md) | Firebase setup, Expo configuration, builds |

## 🔧 Configuration Required

Before using this template, you need to configure:

### Firebase (Required)
1. Create a Firebase project at [console.firebase.google.com](https://console.firebase.google.com)
2. Enable Authentication (Email/Password + Google)
3. Download configuration files for mobile app
4. Generate service account key for backend

### Expo (Required for mobile)
1. Create an Expo account at [expo.dev](https://expo.dev)
2. Create a new project
3. Configure EAS Build

See detailed instructions in [mobile-app/README.md](mobile-app/README.md).

## 🧪 Development Commands

```bash
# Backend
make up              # Start all services
make logs            # View logs
make shell           # Django shell
make test            # Run tests
make migrate         # Run migrations

# Mobile App
cd mobile-app
npm start            # Start Expo dev server
npm run android      # Run on Android
npm run ios          # Run on iOS
```

## 📱 API Client Generation

The mobile app uses a TypeScript API client generated from the backend's OpenAPI schema:

```bash
# Ensure backend is running, then:
make generate-api-client
```

## 🚢 Deployment

### Backend
See [backend/README.md](backend/README.md) for Docker production deployment.

### Mobile App
See [mobile-app/README.md](mobile-app/README.md) for EAS Build and app store submission.

## 📄 License

MIT License

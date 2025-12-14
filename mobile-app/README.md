# Mobile App - Expo React Native

Expo React Native mobile application with Firebase Authentication and Push Notifications.

## 🚀 Quick Start

### Prerequisites
- [Node.js](https://nodejs.org/) 18+
- [Expo CLI](https://docs.expo.dev/get-started/installation/): `npm install -g expo-cli`
- [EAS CLI](https://docs.expo.dev/eas/): `npm install -g eas-cli`
- Physical device or emulator for development builds

### 1. Install Dependencies

```bash
cd mobile-app
npm install
```

### 2. Configure Firebase & Expo

Follow the setup guides below, then:

```bash
# Start development server
npm start

# Or run on specific platform
npm run android
npm run ios
```

## 🔥 Firebase Setup

### Step 1: Create Firebase Project

1. Go to [Firebase Console](https://console.firebase.google.com)
2. Click **Add Project**
3. Enter project name and follow the wizard
4. Once created, go to **Project Settings**

### Step 2: Enable Authentication

1. In Firebase Console, go to **Authentication** → **Sign-in method**
2. Enable **Email/Password**
3. Enable **Google** (required for Google Sign-In)
   - Configure OAuth consent screen if prompted
   - Note the Web Client ID

### Step 3: Add Android App

1. In **Project Settings** → **Your apps**, click **Add app** → **Android**
2. Enter package name: `com.yourcompany.mobileapp` (must match `app.config.js`)
3. Download `google-services.json`
4. Place it in `mobile-app/` folder

### Step 4: Add iOS App

1. Click **Add app** → **iOS**
2. Enter bundle ID: `com.yourcompany.mobileapp` (must match `app.config.js`)
3. Download `GoogleService-Info.plist`
4. Place it in `mobile-app/` folder

### Step 5: Add SHA Fingerprints (Android)

For Google Sign-In to work on Android, you need to add SHA-1 and SHA-256 fingerprints:

```bash
# Get fingerprints from EAS
eas credentials

# Select Android → Keystore → Show credentials
# Copy SHA-1 and SHA-256 fingerprints
```

Then in Firebase Console:
1. Go to **Project Settings** → **Your apps** → **Android app**
2. Click **Add fingerprint**
3. Add both SHA-1 and SHA-256

### Step 6: Download Updated Config

After adding fingerprints, download the updated `google-services.json` and replace the old one.

## 📱 Expo Setup

### Step 1: Create Expo Account

1. Go to [expo.dev](https://expo.dev) and create an account
2. Login via CLI: `eas login`

### Step 2: Create Project

```bash
# Initialize EAS for your project
eas init

# This will create a project on expo.dev and update app.config.js
```

### Step 3: Update Configuration

Edit `app.config.js` and update:

```javascript
// Your app identifiers
bundleIdentifier: "com.yourcompany.mobileapp",  // iOS
package: "com.yourcompany.mobileapp",            // Android

// EAS configuration
extra: {
  eas: {
    projectId: "your-eas-project-id",  // From eas init
  },
},
owner: "your-expo-username",
```

### Step 4: Set Environment Variables

Create `.env` file or set in EAS:

```bash
# Backend API URL
EXPO_PUBLIC_API_URL=http://localhost:8000

# Google Web Client ID (from Firebase Console)
EXPO_PUBLIC_GOOGLE_WEB_CLIENT_ID=your-web-client-id.apps.googleusercontent.com
```

For EAS builds, set secrets:

```bash
# Firebase config files
eas secret:create --scope project --name GOOGLE_SERVICES_JSON --type file --value ./google-services.json
eas secret:create --scope project --name GOOGLE_SERVICE_INFO_PLIST --type file --value ./GoogleService-Info.plist
```

## 🏗️ Development Builds

This app uses native Firebase modules, so you need a **development build** (not Expo Go).

### Build for Android

```bash
# Development build (for testing)
eas build --platform android --profile development

# Install on device/emulator
# Download the APK from the build page and install
```

### Build for iOS

```bash
# Development build (for simulator)
eas build --platform ios --profile development-simulator

# Development build (for device)
eas build --platform ios --profile development
```

### Local Development

After installing a development build:

```bash
# Start the dev server
npm start

# The app will connect to the dev server automatically
```

## 🔔 Push Notifications

Push notifications are configured using Expo Push Notification service.

### How It Works

1. App registers for push notifications on startup
2. Expo Push Token is sent to Django backend
3. Backend stores token in `PushToken` model
4. Backend sends notifications via Expo Push API

### Testing Push Notifications

1. Build and install a development build
2. Login to the app
3. Check Django admin for registered push tokens
4. Use Expo Push Tool: https://expo.dev/notifications

## 📁 Project Structure

```
mobile-app/
├── app/                    # File-based routes (Expo Router)
│   ├── _layout.tsx         # Root layout
│   ├── index.tsx           # Entry redirect
│   ├── (auth)/             # Auth screens (login, register)
│   └── (app)/              # Protected screens
├── src/
│   ├── api/                # Generated TypeScript API client
│   ├── context/
│   │   ├── AuthContext.tsx       # Firebase auth state
│   │   └── NotificationsContext.tsx  # Push notifications
│   └── services/
│       ├── auth.ts         # Firebase auth functions
│       └── notifications.ts # Push notification helpers
├── assets/                 # Images and icons
├── app.config.js           # Expo configuration
├── eas.json                # EAS Build configuration
└── package.json
```

## 🔧 Configuration Files

### app.config.js

Main Expo configuration. Update these values:

| Field | Description |
|-------|-------------|
| `name` | App display name |
| `slug` | URL-friendly name |
| `bundleIdentifier` | iOS bundle ID |
| `package` | Android package name |
| `extra.eas.projectId` | EAS project ID |
| `owner` | Expo account username |

### eas.json

EAS Build profiles:

| Profile | Description |
|---------|-------------|
| `development` | Development build with dev client |
| `development-simulator` | iOS simulator build |
| `preview` | Internal testing build |
| `production` | App store build |

## 🚢 Production Deployment

### Build for Stores

```bash
# Android (AAB for Play Store)
eas build --platform android --profile production

# iOS (for App Store)
eas build --platform ios --profile production
```

### Submit to Stores

```bash
# Submit to Google Play
eas submit --platform android

# Submit to App Store
eas submit --platform ios
```

## 🔄 API Client Generation

The TypeScript API client is auto-generated from the backend's OpenAPI schema:

```bash
# From project root (backend must be running)
make generate-api-client
```

This generates type-safe API methods in `src/api/`.

## 🐛 Troubleshooting

### Google Sign-In Not Working

1. Verify SHA fingerprints are added to Firebase
2. Download fresh `google-services.json` after adding fingerprints
3. Rebuild the app (config changes require rebuild)

### Push Notifications Not Received

1. Ensure you're using a development build (not Expo Go)
2. Check that push token is registered in Django admin
3. Verify the device has notification permissions

### API Connection Failed

1. For Android emulator, use `http://10.0.2.2:8000` instead of `localhost`
2. Ensure backend is running
3. Check `EXPO_PUBLIC_API_URL` environment variable

## 📄 License

MIT License

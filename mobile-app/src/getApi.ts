/**
 * Pre-configured API client factory
 * 
 * This module provides a centralized way to create API instances
 * with proper configuration for Firebase authentication.
 */

import {
  Configuration,
  HealthApi,
  UsersApi,
  NotificationsApi,
  Middleware,
  FetchParams,
  RequestContext,
} from './api';
import { getFirebaseIdToken } from './services/auth';

// ============================================================================
// API Configuration
// ============================================================================
// Set EXPO_PUBLIC_API_URL environment variable to your backend URL
// Examples:
//   - Development: http://localhost:8000 or http://10.0.2.2:8000 (Android emulator)
//   - Staging: https://api-staging.yourapp.com
//   - Production: https://api.yourapp.com
// ============================================================================
const API_BASE_URL = process.env.EXPO_PUBLIC_API_URL || 'http://localhost:8000';

/**
 * Middleware to add Firebase authentication header to all requests
 */
const authMiddleware: Middleware = {
  async pre(context: RequestContext): Promise<FetchParams> {
    const token = await getFirebaseIdToken();
    
    const headers = new Headers(context.init.headers);
    if (token) {
      headers.set('Authorization', `Bearer ${token}`);
    }
    
    return {
      url: context.url,
      init: {
        ...context.init,
        headers,
      },
    };
  },
};

/**
 * Create API configuration with Firebase authentication
 */
function createConfiguration(): Configuration {
  return new Configuration({
    basePath: API_BASE_URL,
    headers: {
      'Accept': 'application/json',
      'Content-Type': 'application/json',
    },
    middleware: [authMiddleware],
  });
}

// Singleton instances
let _healthApi: HealthApi | null = null;
let _usersApi: UsersApi | null = null;
let _notificationsApi: NotificationsApi | null = null;

/**
 * Get HealthApi instance
 */
export function getHealthApi(): HealthApi {
  if (!_healthApi) {
    _healthApi = new HealthApi(createConfiguration());
  }
  return _healthApi;
}

/**
 * Get UsersApi instance
 */
export function getUsersApi(): UsersApi {
  if (!_usersApi) {
    _usersApi = new UsersApi(createConfiguration());
  }
  return _usersApi;
}

/**
 * Get NotificationsApi instance
 */
export function getNotificationsApi(): NotificationsApi {
  if (!_notificationsApi) {
    _notificationsApi = new NotificationsApi(createConfiguration());
  }
  return _notificationsApi;
}

/**
 * Reset all API instances (useful after logout)
 */
export function resetApiInstances(): void {
  _healthApi = null;
  _usersApi = null;
  _notificationsApi = null;
}

/**
 * Convenience object with all API instances
 */
export const api = {
  get health() { return getHealthApi(); },
  get users() { return getUsersApi(); },
  get notifications() { return getNotificationsApi(); },
};

// Re-export types and models for convenience
export * from './api';

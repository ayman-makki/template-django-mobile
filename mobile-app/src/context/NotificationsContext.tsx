/**
 * Notifications context for managing push notifications.
 */

import React, {
    createContext,
    useContext,
    useEffect,
    useState,
    useCallback,
    useRef,
} from "react";
import * as Notifications from "expo-notifications";
import { useAuth } from "./AuthContext";
import {
    registerForPushNotificationsAsync,
    getDeviceInfo,
    addNotificationReceivedListener,
    addNotificationResponseReceivedListener,
} from "../services/notifications";
import { getNotificationsApi } from "../getApi";

interface NotificationsContextType {
    /** The current Expo push token */
    expoPushToken: string | null;
    /** The last received notification */
    notification: Notifications.Notification | null;
    /** Whether push notifications are enabled */
    isEnabled: boolean;
    /** Whether registration is in progress */
    isRegistering: boolean;
    /** Register push token with the backend */
    registerPushToken: () => Promise<void>;
    /** Unregister push token from the backend */
    unregisterPushToken: () => Promise<void>;
    /** Error message if any */
    error: string | null;
}

const NotificationsContext = createContext<NotificationsContextType | undefined>(
    undefined
);

export function NotificationsProvider({
    children,
}: {
    children: React.ReactNode;
}) {
    const { isAuthenticated, isSyncing } = useAuth();
    const [expoPushToken, setExpoPushToken] = useState<string | null>(null);
    const [notification, setNotification] = useState<Notifications.Notification | null>(
        null
    );
    const [isEnabled, setIsEnabled] = useState(false);
    const [isRegistering, setIsRegistering] = useState(false);
    const [error, setError] = useState<string | null>(null);

    const notificationListener = useRef<Notifications.EventSubscription | undefined>(undefined);
    const responseListener = useRef<Notifications.EventSubscription | undefined>(undefined);

    /**
     * Register the push token with the Django backend using the generated API client.
     */
    const registerPushTokenWithBackend = useCallback(
        async (token: string): Promise<boolean> => {
            const deviceInfo = getDeviceInfo();

            try {
                const api = getNotificationsApi();
                await api.notificationsPushTokensRegisterCreate({
                    pushTokenRegister: {
                        token,
                        deviceId: deviceInfo.deviceId,
                        deviceName: deviceInfo.deviceName,
                    },
                });

                console.log("Push token registered with backend successfully");
                return true;
            } catch (err) {
                console.error("Error registering push token with backend:", err);
                return false;
            }
        },
        []
    );

    /**
     * Unregister the push token from the Django backend using the generated API client.
     */
    const unregisterPushTokenFromBackend = useCallback(
        async (token: string): Promise<boolean> => {
            try {
                const api = getNotificationsApi();
                await api.notificationsPushTokensUnregisterCreate({
                    pushTokenUnregister: {
                        token,
                    },
                });

                console.log("Push token unregistered from backend successfully");
                return true;
            } catch (err) {
                console.error("Error unregistering push token from backend:", err);
                return false;
            }
        },
        []
    );

    /**
     * Register for push notifications.
     */
    const registerPushToken = useCallback(async () => {
        if (isRegistering) return;

        setIsRegistering(true);
        setError(null);

        try {
            const token = await registerForPushNotificationsAsync();

            if (token) {
                setExpoPushToken(token);
                setIsEnabled(true);

                // Register with backend if authenticated and not syncing
                if (isAuthenticated && !isSyncing) {
                    await registerPushTokenWithBackend(token);
                }
            } else {
                setIsEnabled(false);
            }
        } catch (err) {
            console.error("Error registering for push notifications:", err);
            setError("Failed to register for push notifications");
        } finally {
            setIsRegistering(false);
        }
    }, [isRegistering, isAuthenticated, isSyncing, registerPushTokenWithBackend]);

    /**
     * Unregister push token.
     */
    const unregisterPushToken = useCallback(async () => {
        if (!expoPushToken) return;

        try {
            await unregisterPushTokenFromBackend(expoPushToken);
            setExpoPushToken(null);
            setIsEnabled(false);
        } catch (err) {
            console.error("Error unregistering push token:", err);
        }
    }, [expoPushToken, unregisterPushTokenFromBackend]);

    // Set up notification listeners
    useEffect(() => {
        // Listener for notifications received while app is foregrounded
        notificationListener.current = addNotificationReceivedListener(
            (notification) => {
                console.log("Notification received:", notification);
                setNotification(notification);
            }
        );

        // Listener for when user taps on a notification
        responseListener.current = addNotificationResponseReceivedListener(
            (response) => {
                console.log("Notification response:", response);
                // Handle notification tap - navigate to appropriate screen based on data
                const data = response.notification.request.content.data;
                if (data) {
                    handleNotificationResponse(data);
                }
            }
        );

        return () => {
            if (notificationListener.current) {
                notificationListener.current.remove();
            }
            if (responseListener.current) {
                responseListener.current.remove();
            }
        };
    }, []);

    // Register push token when user authenticates and backend sync is complete
    useEffect(() => {
        if (isAuthenticated && !isSyncing && !expoPushToken) {
            registerPushToken();
        }
    }, [isAuthenticated, isSyncing, expoPushToken, registerPushToken]);

    // Re-register token with backend when user changes and sync is complete
    useEffect(() => {
        if (isAuthenticated && !isSyncing && expoPushToken) {
            registerPushTokenWithBackend(expoPushToken);
        }
    }, [isAuthenticated, isSyncing, expoPushToken, registerPushTokenWithBackend]);

    return (
        <NotificationsContext.Provider
            value={{
                expoPushToken,
                notification,
                isEnabled,
                isRegistering,
                registerPushToken,
                unregisterPushToken,
                error,
            }}
        >
            {children}
        </NotificationsContext.Provider>
    );
}

/**
 * Handle notification response (when user taps on notification).
 * This can be extended to navigate to specific screens based on notification type.
 */
function handleNotificationResponse(data: Record<string, unknown>) {
    const type = data.type as string;

    switch (type) {
        default:
            console.log("Unknown notification type:", type);
    }
}

export function useNotifications(): NotificationsContextType {
    const context = useContext(NotificationsContext);
    if (context === undefined) {
        throw new Error(
            "useNotifications must be used within a NotificationsProvider"
        );
    }
    return context;
}

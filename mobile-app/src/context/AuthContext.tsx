import React, {
    createContext,
    useContext,
    useEffect,
    useState,
    useMemo,
    useCallback,
} from "react";
import {
    onAuthStateChanged,
    signInWithEmail,
    signUpWithEmail,
    signInWithGoogle,
    signOut as firebaseSignOut,
    sendPasswordResetEmail,
    User,
} from "../services/auth";
import { getUsersApi, resetApiInstances } from "../getApi";

interface FirebaseError {
    code: string;
    message: string;
}

/**
 * Backend user profile from Django
 */
interface BackendUser {
    id: number;
    email: string;
    username: string;
    first_name: string;
    last_name: string;
    phone_number: string;
    role: string;
    status: string;
    preferred_language: string;
    firebase_uid: string;
    created_at: string;
    modified_at: string;
}

interface AuthContextType {
    /** Firebase user object */
    user: User | null;
    /** Backend user profile from Django */
    backendUser: BackendUser | null;
    /** Loading state for auth operations */
    isLoading: boolean;
    /** Whether the user is authenticated */
    isAuthenticated: boolean;
    /** Whether the backend sync is in progress */
    isSyncing: boolean;
    /** Sign in with email and password */
    signIn: (email: string, password: string) => Promise<void>;
    /** Sign up with email and password */
    signUp: (email: string, password: string) => Promise<void>;
    /** Sign in with Google */
    signInGoogle: () => Promise<void>;
    /** Sign out */
    signOut: () => Promise<void>;
    /** Send password reset email */
    resetPassword: (email: string) => Promise<void>;
    /** Sync user profile with backend */
    syncWithBackend: (data?: { firstName?: string; lastName?: string; phoneNumber?: string }) => Promise<void>;
    /** Refresh backend user data */
    refreshBackendUser: () => Promise<void>;
    /** Current error message */
    error: string | null;
    /** Clear error message */
    clearError: () => void;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export function AuthProvider({ children }: { children: React.ReactNode }) {
    const [user, setUser] = useState<User | null>(null);
    const [backendUser, setBackendUser] = useState<BackendUser | null>(null);
    const [isLoading, setIsLoading] = useState(true);
    const [isSyncing, setIsSyncing] = useState(false);
    const [error, setError] = useState<string | null>(null);

    /**
     * Fetch the user profile from the Django backend
     */
    const fetchBackendUser = useCallback(async (): Promise<BackendUser | null> => {
        try {
            const api = getUsersApi();
            const response = await api.usersMeRetrieve();
            return response as unknown as BackendUser;
        } catch (err) {
            console.error("Error fetching backend user:", err);
            return null;
        }
    }, []);

    /**
     * Sync user data with the Django backend
     */
    const syncWithBackend = useCallback(async (data?: { firstName?: string; lastName?: string; phoneNumber?: string }) => {
        if (!user) return;

        setIsSyncing(true);
        try {
            const api = getUsersApi();

            // Prepare sync data
            const syncData: Record<string, string> = {};

            if (data?.firstName) {
                syncData.first_name = data.firstName;
            } else if (user.displayName) {
                const nameParts = user.displayName.split(" ");
                syncData.first_name = nameParts[0] || "";
            }

            if (data?.lastName) {
                syncData.last_name = data.lastName;
            } else if (user.displayName) {
                const nameParts = user.displayName.split(" ");
                syncData.last_name = nameParts.slice(1).join(" ") || "";
            }

            if (data?.phoneNumber) {
                syncData.phone_number = data.phoneNumber;
            }

            // Call sync endpoint using PATCH to update user profile
            const response = await api.usersMePartialUpdate({ patchedUserCurrent: syncData as any });
            setBackendUser(response as unknown as BackendUser);
        } catch (err) {
            console.error("Error syncing with backend:", err);
            // Don't throw - sync failures shouldn't block the user
        } finally {
            setIsSyncing(false);
        }
    }, [user]);

    /**
     * Refresh backend user data
     */
    const refreshBackendUser = useCallback(async () => {
        const userData = await fetchBackendUser();
        if (userData) {
            setBackendUser(userData);
        }
    }, [fetchBackendUser]);

    useEffect(() => {
        // Subscribe to auth state changes
        const unsubscribe = onAuthStateChanged(async (firebaseUser) => {
            setUser(firebaseUser);

            if (firebaseUser) {
                // User is signed in - fetch their backend profile
                setIsSyncing(true);
                try {
                    const userData = await fetchBackendUser();
                    setBackendUser(userData);
                } catch (err) {
                    console.error("Error fetching backend user on auth change:", err);
                } finally {
                    setIsSyncing(false);
                }
            } else {
                // User is signed out - clear backend user
                setBackendUser(null);
                resetApiInstances();
            }

            setIsLoading(false);
        });

        // Cleanup subscription on unmount
        return unsubscribe;
    }, [fetchBackendUser]);

    const clearError = useCallback(() => {
        setError(null);
    }, []);

    const signIn = useCallback(async (email: string, password: string) => {
        try {
            setError(null);
            setIsLoading(true);
            await signInWithEmail(email, password);
            // Backend user will be fetched by onAuthStateChanged
        } catch (err: unknown) {
            const firebaseError = err as FirebaseError;
            setError(getErrorMessage(firebaseError.code));
            throw err;
        } finally {
            setIsLoading(false);
        }
    }, []);

    const signUp = useCallback(async (email: string, password: string) => {
        try {
            setError(null);
            setIsLoading(true);
            await signUpWithEmail(email, password);
            // Backend user will be created automatically by FirebaseAuthentication
            // and fetched by onAuthStateChanged
        } catch (err: unknown) {
            const firebaseError = err as FirebaseError;
            setError(getErrorMessage(firebaseError.code));
            throw err;
        } finally {
            setIsLoading(false);
        }
    }, []);

    const signInGoogle = useCallback(async () => {
        try {
            setError(null);
            setIsLoading(true);
            await signInWithGoogle();
            // Backend user will be created/fetched automatically
        } catch (err: unknown) {
            const firebaseError = err as FirebaseError;
            setError(getErrorMessage(firebaseError.code));
            throw err;
        } finally {
            setIsLoading(false);
        }
    }, []);

    const signOut = useCallback(async () => {
        try {
            setError(null);
            await firebaseSignOut();
            setBackendUser(null);
            resetApiInstances();
        } catch (err: unknown) {
            const firebaseError = err as FirebaseError;
            setError(getErrorMessage(firebaseError.code));
            throw err;
        }
    }, []);

    const resetPassword = useCallback(async (email: string) => {
        try {
            setError(null);
            await sendPasswordResetEmail(email);
        } catch (err: unknown) {
            const firebaseError = err as FirebaseError;
            setError(getErrorMessage(firebaseError.code));
            throw err;
        }
    }, []);

    const value = useMemo(
        () => ({
            user,
            backendUser,
            isLoading,
            isAuthenticated: !!user,
            isSyncing,
            signIn,
            signUp,
            signInGoogle,
            signOut,
            resetPassword,
            syncWithBackend,
            refreshBackendUser,
            error,
            clearError,
        }),
        [
            user,
            backendUser,
            isLoading,
            isSyncing,
            signIn,
            signUp,
            signInGoogle,
            signOut,
            resetPassword,
            syncWithBackend,
            refreshBackendUser,
            error,
            clearError,
        ]
    );

    return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

export function useAuth(): AuthContextType {
    const context = useContext(AuthContext);
    if (context === undefined) {
        throw new Error("useAuth must be used within an AuthProvider");
    }
    return context;
}

/**
 * Convert Firebase error codes to user-friendly messages
 */
function getErrorMessage(errorCode: string): string {
    switch (errorCode) {
        case "auth/invalid-email":
            return "L'adresse email est invalide.";
        case "auth/user-disabled":
            return "Ce compte a été désactivé.";
        case "auth/user-not-found":
            return "Aucun compte trouvé avec cette adresse email.";
        case "auth/wrong-password":
            return "Mot de passe incorrect.";
        case "auth/email-already-in-use":
            return "Cette adresse email est déjà utilisée.";
        case "auth/weak-password":
            return "Le mot de passe doit contenir au moins 6 caractères.";
        case "auth/network-request-failed":
            return "Erreur de connexion. Vérifiez votre connexion internet.";
        case "auth/too-many-requests":
            return "Trop de tentatives. Veuillez réessayer plus tard.";
        case "auth/operation-not-allowed":
            return "Cette méthode de connexion n'est pas activée.";
        case "auth/invalid-credential":
            return "Les identifiants sont invalides.";
        default:
            return "Une erreur est survenue. Veuillez réessayer.";
    }
}

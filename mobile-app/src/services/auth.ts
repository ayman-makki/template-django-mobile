import {
    getAuth,
    signInWithEmailAndPassword,
    createUserWithEmailAndPassword,
    signOut as firebaseSignOut,
    sendPasswordResetEmail as firebaseSendPasswordResetEmail,
    onAuthStateChanged as firebaseOnAuthStateChanged,
    signInWithCredential,
    GoogleAuthProvider,
} from "@react-native-firebase/auth";
import type { FirebaseAuthTypes } from "@react-native-firebase/auth";
import { GoogleSignin } from "@react-native-google-signin/google-signin";

export type User = FirebaseAuthTypes.User;

// ============================================================================
// Google Sign-In Configuration
// ============================================================================
// The webClientId is the "Web client" OAuth 2.0 Client ID from your Firebase project.
// You can find it in:
// 1. Firebase Console > Project Settings > General > Your apps > Web app
// 2. Or in google-services.json under "oauth_client" with "client_type": 3
//
// TODO: Set GOOGLE_WEB_CLIENT_ID environment variable or update this value
// ============================================================================
GoogleSignin.configure({
    webClientId: process.env.EXPO_PUBLIC_GOOGLE_WEB_CLIENT_ID || "YOUR_WEB_CLIENT_ID.apps.googleusercontent.com",
});

const auth = getAuth();

/**
 * Sign in with email and password
 */
export async function signInWithEmail(email: string, password: string) {
    return signInWithEmailAndPassword(auth, email, password);
}

/**
 * Create a new account with email and password
 */
export async function signUpWithEmail(email: string, password: string) {
    return createUserWithEmailAndPassword(auth, email, password);
}

/**
 * Sign in with Google
 */
export async function signInWithGoogle() {
    // Check if device supports Google Play Services
    await GoogleSignin.hasPlayServices({ showPlayServicesUpdateDialog: true });

    // Get the user's ID token
    const signInResult = await GoogleSignin.signIn();

    // Get the ID token from the sign-in result
    const idToken = signInResult.data?.idToken;

    if (!idToken) {
        throw new Error("No ID token found");
    }

    // Create a Google credential with the token
    const googleCredential = GoogleAuthProvider.credential(idToken);

    // Sign-in the user with the credential
    return signInWithCredential(auth, googleCredential);
}

/**
 * Sign out the current user
 */
export async function signOut(): Promise<void> {
    // Check if user signed in with Google
    const isSignedInWithGoogle = await GoogleSignin.getCurrentUser();
    if (isSignedInWithGoogle) {
        await GoogleSignin.signOut();
    }

    return firebaseSignOut(auth);
}

/**
 * Send password reset email
 */
export async function sendPasswordResetEmail(email: string): Promise<void> {
    return firebaseSendPasswordResetEmail(auth, email);
}

/**
 * Get the current user
 */
export function getCurrentUser() {
    return auth.currentUser;
}

/**
 * Subscribe to auth state changes
 */
export function onAuthStateChanged(
    callback: (user: User | null) => void
): () => void {
    return firebaseOnAuthStateChanged(auth, callback);
}

/**
 * Get the Firebase ID token for the current user.
 * This token should be sent to the Django backend in the Authorization header.
 * 
 * @param forceRefresh - If true, forces a token refresh even if the current token is still valid
 * @returns The Firebase ID token, or null if no user is signed in
 */
export async function getFirebaseIdToken(forceRefresh: boolean = false): Promise<string | null> {
    const user = auth.currentUser;
    if (!user) {
        return null;
    }
    
    try {
        const token = await user.getIdToken(forceRefresh);
        return token;
    } catch (error) {
        console.error("Error getting Firebase ID token:", error);
        return null;
    }
}

/**
 * Get the Firebase ID token result with additional claims.
 * Useful for checking custom claims set by the backend.
 * 
 * @param forceRefresh - If true, forces a token refresh
 * @returns The token result with claims, or null if no user is signed in
 */
export async function getFirebaseIdTokenResult(forceRefresh: boolean = false) {
    const user = auth.currentUser;
    if (!user) {
        return null;
    }
    
    try {
        return await user.getIdTokenResult(forceRefresh);
    } catch (error) {
        console.error("Error getting Firebase ID token result:", error);
        return null;
    }
}

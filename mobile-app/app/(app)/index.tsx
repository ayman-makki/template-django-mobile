import React from "react";
import { View, Text, TouchableOpacity, StyleSheet } from "react-native";
import { SafeAreaView } from "react-native-safe-area-context";
import { useAuth } from "../../src/context/AuthContext";

export default function HomeScreen() {
    const { user, signOut } = useAuth();

    const handleSignOut = async () => {
        try {
            await signOut();
        } catch {
            // Error is handled by AuthContext
        }
    };

    return (
        <SafeAreaView style={styles.container}>
            <View style={styles.content}>
                <View style={styles.header}>
                    <Text style={styles.title}>Bienvenue !</Text>
                    <Text style={styles.subtitle}>
                        Vous êtes connecté en tant que
                    </Text>
                    <Text style={styles.email}>{user?.email}</Text>
                </View>

                <View style={styles.card}>
                    <Text style={styles.cardTitle}>Informations du compte</Text>
                    <View style={styles.infoRow}>
                        <Text style={styles.infoLabel}>Email:</Text>
                        <Text style={styles.infoValue}>{user?.email}</Text>
                    </View>
                    <View style={styles.infoRow}>
                        <Text style={styles.infoLabel}>UID:</Text>
                        <Text style={styles.infoValue} numberOfLines={1}>
                            {user?.uid}
                        </Text>
                    </View>
                    <View style={styles.infoRow}>
                        <Text style={styles.infoLabel}>Email vérifié:</Text>
                        <Text style={styles.infoValue}>
                            {user?.emailVerified ? "Oui" : "Non"}
                        </Text>
                    </View>
                </View>

                <TouchableOpacity
                    style={styles.signOutButton}
                    onPress={handleSignOut}
                >
                    <Text style={styles.signOutButtonText}>Se déconnecter</Text>
                </TouchableOpacity>
            </View>
        </SafeAreaView>
    );
}

const styles = StyleSheet.create({
    container: {
        flex: 1,
        backgroundColor: "#F3F4F6",
    },
    content: {
        flex: 1,
        padding: 24,
    },
    header: {
        alignItems: "center",
        marginBottom: 32,
        marginTop: 24,
    },
    title: {
        fontSize: 32,
        fontWeight: "bold",
        color: "#1F2937",
        marginBottom: 8,
    },
    subtitle: {
        fontSize: 16,
        color: "#6B7280",
    },
    email: {
        fontSize: 18,
        fontWeight: "600",
        color: "#3B82F6",
        marginTop: 4,
    },
    card: {
        backgroundColor: "#ffffff",
        borderRadius: 12,
        padding: 20,
        shadowColor: "#000",
        shadowOffset: { width: 0, height: 2 },
        shadowOpacity: 0.1,
        shadowRadius: 4,
        elevation: 3,
        marginBottom: 24,
    },
    cardTitle: {
        fontSize: 18,
        fontWeight: "600",
        color: "#1F2937",
        marginBottom: 16,
    },
    infoRow: {
        flexDirection: "row",
        justifyContent: "space-between",
        paddingVertical: 8,
        borderBottomWidth: 1,
        borderBottomColor: "#E5E7EB",
    },
    infoLabel: {
        fontSize: 14,
        color: "#6B7280",
    },
    infoValue: {
        fontSize: 14,
        color: "#1F2937",
        fontWeight: "500",
        flex: 1,
        textAlign: "right",
        marginLeft: 16,
    },
    signOutButton: {
        backgroundColor: "#EF4444",
        borderRadius: 8,
        padding: 14,
        alignItems: "center",
        marginTop: "auto",
    },
    signOutButtonText: {
        color: "#ffffff",
        fontSize: 16,
        fontWeight: "600",
    },
});

import { Slot } from "expo-router";
import { AuthProvider } from "../src/context/AuthContext";
import { NotificationsProvider } from "../src/context/NotificationsContext";

export default function RootLayout() {
  return (
    <AuthProvider>
      <NotificationsProvider>
        <Slot />
      </NotificationsProvider>
    </AuthProvider>
  );
}

export default {
  expo: {
    // =========================================================================
    // TEMPLATE CONFIGURATION - Update these values for your project
    // =========================================================================
    name: "mobile-app", // Your app display name
    slug: "mobile-app", // Your app slug (used in URLs)
    version: "1.0.0",
    orientation: "portrait",
    icon: "./assets/images/icon.png",
    scheme: "mobile-app", // Deep linking scheme
    userInterfaceStyle: "automatic",
    newArchEnabled: true,

    // =========================================================================
    // iOS Configuration
    // =========================================================================
    ios: {
      supportsTablet: true,
      // TODO: Update with your iOS bundle identifier
      bundleIdentifier: "com.yourcompany.mobileapp",
      // Firebase config file - set via EAS secrets or local file
      googleServicesFile:
        process.env.GOOGLE_SERVICE_INFO_PLIST || "./GoogleService-Info.plist",
      infoPlist: {
        ITSAppUsesNonExemptEncryption: false,
      },
    },

    // =========================================================================
    // Android Configuration
    // =========================================================================
    android: {
      adaptiveIcon: {
        backgroundColor: "#E6F4FE",
        foregroundImage: "./assets/images/android-icon-foreground.png",
        backgroundImage: "./assets/images/android-icon-background.png",
        monochromeImage: "./assets/images/android-icon-monochrome.png",
      },
      edgeToEdgeEnabled: true,
      predictiveBackGestureEnabled: false,
      // TODO: Update with your Android package name
      package: "com.yourcompany.mobileapp",
      // Firebase config file - set via EAS secrets or local file
      googleServicesFile:
        process.env.GOOGLE_SERVICES_JSON || "./google-services.json",
    },

    // =========================================================================
    // Web Configuration
    // =========================================================================
    web: {
      output: "static",
      favicon: "./assets/images/favicon.png",
    },

    // =========================================================================
    // Plugins
    // =========================================================================
    plugins: [
      "expo-router",
      "expo-notifications",
      [
        "expo-splash-screen",
        {
          image: "./assets/images/splash-icon.png",
          imageWidth: 200,
          resizeMode: "contain",
          backgroundColor: "#ffffff",
          dark: {
            backgroundColor: "#000000",
          },
        },
      ],
      "@react-native-firebase/app",
      "@react-native-firebase/auth",
      [
        "@react-native-google-signin/google-signin",
        {
          // TODO: Update with your iOS URL scheme from GoogleService-Info.plist
          // Format: com.googleusercontent.apps.YOUR_CLIENT_ID
          iosUrlScheme: process.env.GOOGLE_IOS_URL_SCHEME || "com.googleusercontent.apps.YOUR_CLIENT_ID",
        },
      ],
    ],

    // =========================================================================
    // Experiments
    // =========================================================================
    experiments: {
      typedRoutes: true,
      reactCompiler: true,
    },

    // =========================================================================
    // EAS Configuration
    // =========================================================================
    extra: {
      router: {},
      eas: {
        // TODO: Update with your EAS project ID from expo.dev
        projectId: process.env.EAS_PROJECT_ID || "YOUR_EAS_PROJECT_ID",
      },
    },
    // TODO: Update with your Expo account username
    owner: process.env.EXPO_OWNER || "your-expo-username",

    // =========================================================================
    // Updates (OTA)
    // =========================================================================
    updates: {
      // TODO: Update with your EAS project ID
      url: `https://u.expo.dev/${process.env.EAS_PROJECT_ID || "YOUR_EAS_PROJECT_ID"}`,
    },
    runtimeVersion: {
      policy: "appVersion",
    },
  },
};

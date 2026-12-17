import { Ionicons } from "@expo/vector-icons";
import { router, Tabs } from "expo-router";
import { Pressable, View, type ColorValue } from "react-native";

import colors from "@/theme/colors";

type IconName = keyof typeof Ionicons.glyphMap;

function tabIcon(name: IconName) {
  return function TabIcon({ color, size }: { color: ColorValue; size: number }) {
    return <Ionicons name={name} color={color as string} size={size} />;
  };
}

/** Center camera FAB: opens the identify flow instead of switching tabs. */
function CameraButton() {
  return (
    <View className="flex-1 items-center">
      <Pressable
        accessibilityRole="button"
        accessibilityLabel="Identify a plant"
        onPress={() => router.push("/identify/scan")}
        className="-mt-5 h-14 w-14 items-center justify-center rounded-full bg-primary active:bg-primary-dark"
      >
        <Ionicons name="camera" size={26} color="white" />
      </Pressable>
    </View>
  );
}

export default function TabsLayout() {
  return (
    <Tabs
      screenOptions={{
        headerShown: false,
        tabBarActiveTintColor: colors.primary.DEFAULT,
        tabBarInactiveTintColor: colors.ink.faint,
        tabBarLabelStyle: { fontFamily: "PlusJakartaSans_600SemiBold", fontSize: 11 },
      }}
    >
      <Tabs.Screen name="index" options={{ title: "Today", tabBarIcon: tabIcon("home-outline") }} />
      <Tabs.Screen name="plants" options={{ title: "My Plants", tabBarIcon: tabIcon("leaf-outline") }} />
      <Tabs.Screen name="capture" options={{ title: "", tabBarButton: () => <CameraButton /> }} />
      <Tabs.Screen
        name="reminders"
        options={{ title: "Reminders", tabBarIcon: tabIcon("notifications-outline") }}
      />
      <Tabs.Screen name="profile" options={{ title: "Profile", tabBarIcon: tabIcon("person-outline") }} />
    </Tabs>
  );
}

import { router } from "expo-router";
import { Text, View } from "react-native";

import { Button } from "@/components/Button";
import { Placeholder } from "@/components/Placeholder";
import { Screen } from "@/components/Screen";

export default function Welcome() {
  return (
    <Screen scroll={false}>
      <View className="flex-row justify-between items-center">
        <Text className="font-bold text-lg text-ink">Verdant</Text>
        <Text className="font-medium text-ink-muted" onPress={() => router.replace("/(tabs)")}>
          Skip
        </Text>
      </View>
      <View className="flex-1 justify-center">
        <Placeholder
          title="Welcome"
          notes={["Plant illustration over pastel circles", 'Floating chips: "24° Tel Aviv", "Water in 2 days"']}
        />
      </View>
      <Button label="Let's get started" onPress={() => router.push("/identify/scan")} />
      <Button label="I already have an account" variant="ghost" onPress={() => router.push("/sign-in")} />
    </Screen>
  );
}

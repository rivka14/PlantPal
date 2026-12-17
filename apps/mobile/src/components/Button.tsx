import { Pressable, Text } from "react-native";

type Props = { label: string; onPress?: () => void; variant?: "primary" | "ghost" };

export function Button({ label, onPress, variant = "primary" }: Props) {
  const isPrimary = variant === "primary";
  return (
    <Pressable
      accessibilityRole="button"
      onPress={onPress}
      className={`items-center justify-center rounded-full py-4 ${isPrimary ? "bg-primary active:bg-primary-dark" : ""}`}
    >
      <Text className={`font-bold text-base ${isPrimary ? "text-white" : "text-ink"}`}>{label}</Text>
    </Pressable>
  );
}

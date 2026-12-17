import { Text, View } from "react-native";

type Props = { title: string; subtitle?: string; notes?: string[] };

/** Temporary screen body until the real UI from the design lands. */
export function Placeholder({ title, subtitle, notes = [] }: Props) {
  return (
    <View className="gap-3">
      <Text className="font-extrabold text-3xl text-ink">{title}</Text>
      {subtitle ? <Text className="font-sans text-ink-muted">{subtitle}</Text> : null}
      {notes.length > 0 ? (
        <View className="rounded-card bg-mint p-4 gap-1">
          <Text className="font-semibold text-primary">To build (see design)</Text>
          {notes.map((n) => (
            <Text key={n} className="font-sans text-ink-muted">
              • {n}
            </Text>
          ))}
        </View>
      ) : null}
    </View>
  );
}

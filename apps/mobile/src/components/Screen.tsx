import type { ReactNode } from "react";
import { ScrollView, View } from "react-native";
import { SafeAreaView } from "react-native-safe-area-context";

type Props = { children: ReactNode; scroll?: boolean; className?: string };

/** Base screen wrapper: white background, safe area, horizontal padding. */
export function Screen({ children, scroll = true, className = "" }: Props) {
  const body = <View className={`flex-1 px-5 pt-2 pb-6 gap-4 ${className}`}>{children}</View>;
  return (
    <SafeAreaView className="flex-1 bg-surface" edges={["top"]}>
      {scroll ? <ScrollView contentContainerClassName="flex-grow">{body}</ScrollView> : body}
    </SafeAreaView>
  );
}

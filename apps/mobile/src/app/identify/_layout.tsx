import { Stack } from "expo-router";

/** Identify flow: scan → location → analyzing → result. Presented as a full-screen modal. */
export default function IdentifyLayout() {
  return <Stack screenOptions={{ headerShown: false }} />;
}

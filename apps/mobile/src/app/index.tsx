import { Redirect } from "expo-router";

// TODO(auth): redirect to /(tabs) when a session exists.
export default function Index() {
  return <Redirect href="/welcome" />;
}

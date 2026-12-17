import { Placeholder } from "@/components/Placeholder";
import { Screen } from "@/components/Screen";

export default function SignIn() {
  return (
    <Screen>
      <Placeholder title="Sign in" notes={["Supabase email sign-in (auth only)", "On success → /(tabs)"]} />
    </Screen>
  );
}

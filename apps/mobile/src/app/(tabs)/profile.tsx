import { Placeholder } from "@/components/Placeholder";
import { Screen } from "@/components/Screen";

export default function Profile() {
  return (
    <Screen>
      <Placeholder
        title="Profile"
        subtitle="GET/PATCH /v1/me"
        notes={["Name, default location (country/city)", "Sign out"]}
      />
    </Screen>
  );
}

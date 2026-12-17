import { Link } from "expo-router";

import { Placeholder } from "@/components/Placeholder";
import { Screen } from "@/components/Screen";

export default function Home() {
  return (
    <Screen>
      <Placeholder
        title="Good afternoon"
        subtitle="Home dashboard · GET /v1/dashboard"
        notes={[
          "Date + streak chip (12 days)",
          'Teal hero card "3 plants to water" + progress ring (1/4)',
          "Weather tile + Next up tile",
          "Today's tasks: pastel rows, status text, check buttons",
          '"All plants" link',
        ]}
      />
      <Link href="/plant/demo" className="font-semibold text-primary">
        Open a demo plant →
      </Link>
    </Screen>
  );
}

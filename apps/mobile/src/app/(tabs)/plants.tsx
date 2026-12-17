import { Link } from "expo-router";

import { Placeholder } from "@/components/Placeholder";
import { Screen } from "@/components/Screen";

export default function MyPlants() {
  return (
    <Screen>
      <Placeholder
        title="My Plants"
        subtitle="6 plants · 3 need water · GET /v1/plants"
        notes={[
          "Search button",
          "Filter chips: All | Thirsty | Indoor | Outdoor",
          "2-column grid of pastel plant cards: status badge, name, room, quick-water button",
        ]}
      />
      <Link href="/plant/demo" className="font-semibold text-primary">
        Open a demo plant →
      </Link>
    </Screen>
  );
}

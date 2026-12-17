import { Link, useLocalSearchParams } from "expo-router";

import { Button } from "@/components/Button";
import { Placeholder } from "@/components/Placeholder";
import { Screen } from "@/components/Screen";

export default function PlantPage() {
  const { id } = useLocalSearchParams<{ id: string }>();
  return (
    <Screen>
      <Placeholder
        title="Monstera"
        subtitle={`Plant ${id} · GET /v1/plants/{id}`}
        notes={[
          "Illustration header with back + bell buttons, room & difficulty chips",
          "Name, scientific name, added N months ago",
          "Info tiles: Water every N days, Light, Today's weather",
          'Watering history heatmap (17 weeks; On time / Late / Missed / Not due) · GET /heatmap',
          "Stats tiles: % on time, current streak, missed",
        ]}
      />
      <Button label="I watered it" />
      <Link href={`/plant/${id}/reminders`} className="font-semibold text-primary">
        Reminders →
      </Link>
    </Screen>
  );
}

import { useLocalSearchParams } from "expo-router";

import { Button } from "@/components/Button";
import { Placeholder } from "@/components/Placeholder";
import { Screen } from "@/components/Screen";

export default function PlantReminders() {
  const { id } = useLocalSearchParams<{ id: string }>();
  return (
    <Screen>
      <Placeholder
        title="Reminders"
        subtitle={`Plant ${id} · GET/PUT /v1/plants/{id}/reminder`}
        notes={[
          'Notification preview card ("Watered ✓" / "Later")',
          "Watering frequency stepper (− Every 4 days +) + AI suggestion line",
          "Reminder time: 08:00 / 18:00 / Custom",
          '"Adjust for weather" toggle',
        ]}
      />
      <Button label="Save reminders" />
    </Screen>
  );
}

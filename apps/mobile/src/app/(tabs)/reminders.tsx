import { Placeholder } from "@/components/Placeholder";
import { Screen } from "@/components/Screen";

export default function RemindersTab() {
  return (
    <Screen>
      <Placeholder
        title="Reminders"
        subtitle="All plant reminders"
        notes={["List of plants with their reminder time/frequency", "Tap → /plant/[id]/reminders"]}
      />
    </Screen>
  );
}

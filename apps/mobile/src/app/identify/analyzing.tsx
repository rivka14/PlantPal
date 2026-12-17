import { router } from "expo-router";

import { Button } from "@/components/Button";
import { Placeholder } from "@/components/Placeholder";
import { Screen } from "@/components/Screen";

export default function Analyzing() {
  return (
    <Screen scroll={false}>
      <Placeholder
        title="Getting to know your plant"
        subtitle="Just a few seconds…"
        notes={[
          "Plant in a ring + progress line",
          "Checklist driven by POST /v1/identify `step` events:",
          "Reading leaf shape → Identifying the species → Checking <city> weather → Building your care plan",
        ]}
      />
      <Button label="See the result →" onPress={() => router.replace("/identify/result")} />
    </Screen>
  );
}

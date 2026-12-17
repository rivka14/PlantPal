import { router } from "expo-router";

import { Button } from "@/components/Button";
import { Placeholder } from "@/components/Placeholder";
import { Screen } from "@/components/Screen";

export default function Result() {
  return (
    <Screen>
      <Placeholder
        title="Monstera"
        subtitle="Monstera deliciosa · Tropical foliage"
        notes={[
          '"Built for your plant" chip + regenerate button',
          "Plant card (photo, names, type tag)",
          "Difficulty card (Easy/Med/Hard bar) + weather card",
          "Climate-fit score ring (9/10) + explanation",
          '"Your care plan" (streamed `care_plan_delta`) + chips',
        ]}
      />
      <Button
        label="Add to My Plants"
        onPress={() => {
          router.dismissAll();
          router.push("/plant/demo");
        }}
      />
    </Screen>
  );
}

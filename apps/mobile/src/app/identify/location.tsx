import { router } from "expo-router";

import { Button } from "@/components/Button";
import { Placeholder } from "@/components/Placeholder";
import { Screen } from "@/components/Screen";

export default function Location() {
  return (
    <Screen>
      <Placeholder
        title="Where's your plant?"
        subtitle="We tailor care to your local climate."
        notes={[
          'Back + progress bar "2 of 3"; "Photo captured" card with thumbnail',
          '"Use my location" (expo-location) or Country + City (GET /v1/geocode)',
          "Indoors / Outdoors cards (selected = teal border + check)",
        ]}
      />
      <Button label="Identify my plant" onPress={() => router.push("/identify/analyzing")} />
    </Screen>
  );
}

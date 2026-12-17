import { router } from "expo-router";

import { Button } from "@/components/Button";
import { Placeholder } from "@/components/Placeholder";
import { Screen } from "@/components/Screen";

export default function Scan() {
  return (
    <Screen scroll={false} className="bg-mint">
      <Placeholder
        title="Scan"
        notes={[
          "Full-screen camera (expo-camera) with mint tint + corner frame",
          "Close (×), mode toggle Identify | Health | Light (only Identify active), flash",
          'Status chip "Leaves detected · hold still"',
          "Bottom bar: Gallery (expo-image-picker), Tap to scan, Flip",
          "Compress (expo-image-manipulator) → POST /v1/photos/upload-url → PUT",
        ]}
      />
      <Button label="Tap to scan" onPress={() => router.push("/identify/location")} />
      <Button label="Close" variant="ghost" onPress={() => router.dismissAll()} />
    </Screen>
  );
}

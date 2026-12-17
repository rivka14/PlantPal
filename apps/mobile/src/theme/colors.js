// Fresh Mint design tokens (see design/design-fresh-mint.png).
// Single source of truth: used by tailwind.config.js and importable from TS.
module.exports = {
  primary: {
    DEFAULT: "#2F6E5A", // buttons, hero card, active tab
    dark: "#1F4D3F",
    light: "#5FA88C",
  },
  mint: {
    DEFAULT: "#E3F4EC", // screen tints, info tiles
    strong: "#C9EBDC",
  },
  ink: {
    DEFAULT: "#16231E", // headings
    muted: "#6B7A74", // secondary text
    faint: "#A7B3AE",
  },
  surface: "#FFFFFF",
  // Pastel accents for plant cards and tiles
  pastel: {
    yellow: "#FFF4D1",
    sky: "#E2EEFB",
    pink: "#FBE4EE",
    lilac: "#ECE6FA",
    green: "#E3F4EC",
  },
  // Watering heatmap / status
  status: {
    onTime: "#2F6E5A",
    late: "#F2C14E",
    missed: "#E46A6A",
    notDue: "#E8EDEA",
  },
};

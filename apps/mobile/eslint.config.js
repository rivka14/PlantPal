const { defineConfig, globalIgnores } = require("eslint/config");
const expoConfig = require("eslint-config-expo/flat");

module.exports = defineConfig([
  globalIgnores(["dist/*", "src/api/schema.d.ts"]),
  expoConfig,
  {
    // TypeScript (tsc) resolves imports, including the "@/" path alias.
    rules: { "import/no-unresolved": "off" },
  },
]);

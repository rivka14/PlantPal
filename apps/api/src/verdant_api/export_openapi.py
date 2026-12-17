"""Write the OpenAPI spec to apps/api/openapi.json (input for mobile's `npm run gen:api`).

Usage: python -m verdant_api.export_openapi
"""

import json
from pathlib import Path

from verdant_api.main import app

OUT = Path(__file__).resolve().parents[2] / "openapi.json"


def main() -> None:
    OUT.write_text(json.dumps(app.openapi(), indent=2, sort_keys=True) + "\n")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()

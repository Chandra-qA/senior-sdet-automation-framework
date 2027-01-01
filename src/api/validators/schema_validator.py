
import json
from pathlib import Path
from typing import Any

from jsonschema import validate
from jsonschema.exceptions import ValidationError


PROJECT_ROOT = Path(__file__).resolve().parents[3]
SCHEMA_DIR = PROJECT_ROOT / "test_data" / "schemas"


class SchemaValidator:
    """Validate API response data against JSON schemas."""

    @staticmethod
    def validate_response(
        response_data: dict[str, Any],
        schema_filename: str,
    ) -> None:

        schema_path = SCHEMA_DIR / schema_filename

        if not schema_path.is_file():
            raise FileNotFoundError(
                f"Schema file not found: {schema_path}"
            )

        with schema_path.open("r", encoding="utf-8") as file:
            schema = json.load(file)

        validate(
            instance=response_data,
            schema=schema,
        )


import csv
import json
from pathlib import Path
from typing import Any

from config.logging_config import get_logger

logger = get_logger(__name__)

PROJECT_ROOT = Path(__file__).resolve().parents[2]
TEST_DATA_DIR = PROJECT_ROOT / "test_data" / "users"


def load_test_data(filename: str) -> dict[str, Any]:
    """Load JSON test data."""

    file_path = TEST_DATA_DIR / filename

    if not file_path.is_file():
        raise FileNotFoundError(f"Test data file not found: {file_path}")

    logger.info("Loading JSON test data: %s", filename)

    with file_path.open("r", encoding="utf-8") as file:
        return json.load(file)


def load_csv_data(filename: str) -> list[dict[str, str]]:
    """Load CSV test data as a list of dictionaries."""

    file_path = TEST_DATA_DIR / filename

    if not file_path.is_file():
        raise FileNotFoundError(f"CSV test data file not found: {file_path}")

    logger.info("Loading CSV test data: %s", filename)

    with file_path.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            raise ValueError(f"CSV file has no header: {filename}")

        return list(reader)

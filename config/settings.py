import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml
from dotenv import load_dotenv


ROOT_DIR = Path(__file__).resolve().parent.parent

# Load local environment variables from the project root.
load_dotenv(ROOT_DIR / ".env")


@dataclass(frozen=True)
class Settings:
    environment: str
    base_url: str
    api_base_url: str
    default_timeout: int
    explicit_timeout: int
    browser_name: str
    headless: bool

    @classmethod
    def load(cls) -> "Settings":
        environment = os.getenv("TEST_ENV", "qa").lower()

        config_file = (
            ROOT_DIR
            / "config"
            / "environments"
            / f"{environment}.yaml"
        )

        if not config_file.is_file():
            raise FileNotFoundError(
                f"Configuration file not found: {config_file}"
            )

        with config_file.open("r", encoding="utf-8") as file:
            config: dict[str, Any] = yaml.safe_load(file) or {}

        required_sections = ("application", "api", "timeouts", "browser")

        for section in required_sections:
            if section not in config:
                raise ValueError(
                    f"Missing '{section}' section in {config_file.name}"
                )

        return cls(
            environment=environment,
            base_url=os.getenv(
                "BASE_URL", config["application"]["base_url"]
            ),
            api_base_url=os.getenv(
                "API_BASE_URL", config["api"]["base_url"]
            ),
            default_timeout=int(
                config["timeouts"]["default"]
            ),
            explicit_timeout=int(
                config["timeouts"]["explicit"]
            ),
            browser_name=os.getenv(
                "BROWSER", config["browser"]["name"]
            ),
            headless=os.getenv(
                "HEADLESS",
                str(config["browser"]["headless"]),
            ).lower() == "true",
        )


settings = Settings.load()
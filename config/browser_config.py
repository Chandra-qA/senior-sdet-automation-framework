
from dataclasses import dataclass
from typing import Literal

from config.settings import settings


BrowserName = Literal["chromium", "firefox", "webkit"]


@dataclass(frozen=True)
class BrowserConfig:
    name: BrowserName
    headless: bool
    slow_mo: int
    timeout: int
    viewport_width: int
    viewport_height: int
    ignore_https_errors: bool


def load_browser_config() -> BrowserConfig:
    browser_name = settings.browser_name.lower()

    supported_browsers = {"chromium", "firefox", "webkit"}

    if browser_name not in supported_browsers:
        raise ValueError(
            f"Unsupported browser: {browser_name}. "
            f"Choose from: {', '.join(sorted(supported_browsers))}"
        )

    return BrowserConfig(
        name=browser_name,  # type: ignore[arg-type]
        headless=settings.headless,
        slow_mo=0,
        timeout=settings.default_timeout * 1000,
        viewport_width=1440,
        viewport_height=900,
        ignore_https_errors=False,
    )


browser_config = load_browser_config()


from playwright.sync_api import Browser, BrowserContext, Playwright

from config.browser_config import BrowserConfig, browser_config
from config.logging_config import get_logger


logger = get_logger(__name__)


class BrowserManager:
    """Centralized browser and browser-context management."""

    def __init__(self, config: BrowserConfig = browser_config):
        self.config = config

    def launch_browser(self, playwright: Playwright) -> Browser:
        """Launch the configured browser."""

        logger.info(
            "Launching %s | headless=%s",
            self.config.name,
            self.config.headless,
        )

        browser_type = getattr(playwright, self.config.name)

        return browser_type.launch(
            headless=self.config.headless,
            slow_mo=self.config.slow_mo,
        )

    def create_context(self, browser: Browser) -> BrowserContext:
        """Create an isolated browser context."""

        logger.info("Creating browser context")

        context = browser_manager.create_context(browser)

        return context

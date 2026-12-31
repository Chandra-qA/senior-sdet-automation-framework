
from playwright.sync_api import Locator, Page

from config.logging_config import get_logger

logger = get_logger(__name__)


class BasePage:
    """Base class containing reusable Playwright page operations."""

    def __init__(self, page: Page) -> None:
        self.page = page

    def navigate(self, url: str) -> None:
        """Navigate to the given URL."""
        logger.info("Navigating to: %s", url)
        self.page.goto(url)

    def get_locator(self, selector: str) -> Locator:
        """Return a locator for the given selector."""
        return self.page.locator(selector)

    def click(self, selector: str) -> None:
        """Click an element identified by the selector."""
        logger.info("Clicking element: %s", selector)
        self.get_locator(selector).click()

    def fill(self, selector: str, value: str) -> None:
        """Fill an input field."""
        logger.info("Filling element: %s", selector)
        self.get_locator(selector).fill(value)

    def get_text(self, selector: str) -> str:
        """Return the inner text of an element."""
        return self.get_locator(selector).inner_text()

    def is_visible(self, selector: str) -> bool:
        """Check whether an element is visible."""
        return self.get_locator(selector).is_visible()

    def get_title(self) -> str:
        """Return the current page title."""
        return self.page.title()

    def wait_for_page_load(self) -> None:
        """Wait until the page load event has fired."""
        self.page.wait_for_load_state("load")

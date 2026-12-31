import logging

from playwright.sync_api import Page

logger = logging.getLogger(__name__)


def test_browser_launch(page: Page):
    logger.info("Verifying browser launch")

    page.set_content(
        """
        <html>
            <head>
                <title>SDET Framework Smoke Test</title>
            </head>
            <body>
                <h1>Playwright Framework Ready</h1>
            </body>
        </html>
        """
    )

    assert page.title() == "SDET Framework Smoke Test"

    heading = page.locator("h1")
    assert heading.inner_text() == "Playwright Framework Ready"
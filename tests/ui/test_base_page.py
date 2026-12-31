
from playwright.sync_api import Page

from src.pages.base_page import BasePage


def test_base_page_operations(page: Page):
    base_page = BasePage(page)

    page.set_content(
        """
        <html>
            <head>
                <title>Base Page Test</title>
            </head>
            <body>
                <h1>Welcome to SDET Framework</h1>
                <input id="username" />
                <button id="submit">Submit</button>
            </body>
        </html>
        """
    )

    assert base_page.get_title() == "Base Page Test"
    assert base_page.get_text("h1") == "Welcome to SDET Framework"

    base_page.fill("#username", "testuser")
    assert page.locator("#username").input_value() == "testuser"

    assert base_page.is_visible("#submit")
    base_page.click("#submit")

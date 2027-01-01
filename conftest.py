
import logging
import re
from pathlib import Path

import pytest
from playwright.sync_api import Browser, BrowserContext, Page, Playwright, sync_playwright

from config.browser_config import browser_config
from config.logging_config import get_logger
from src.core.browser_manager import BrowserManager
from src.core.api_client import APIClient
from src.utilities.test_data_reader import load_test_data
from src.utilities.test_data_factory import TestDataFactory
from src.api.validators.response_validator import ResponseValidator
from src.api.services.user_service import UserService
from src.api.validators.schema_validator import SchemaValidator


ROOT_DIR = Path(__file__).resolve().parent
SCREENSHOT_DIR = ROOT_DIR / "screenshots"
TRACE_DIR = ROOT_DIR / "traces"

SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
TRACE_DIR.mkdir(parents=True, exist_ok=True)

logger = get_logger(__name__)
browser_manager = BrowserManager()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Store test execution reports on the test item.
    This allows fixtures to identify failed tests during teardown.
    """
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)


@pytest.fixture(scope="session")
def playwright() -> Playwright:
    """
    Start Playwright once for the test session.
    """
    logger.info("Starting Playwright")

    with sync_playwright() as playwright_instance:
        yield playwright_instance

    logger.info("Playwright stopped")


@pytest.fixture(scope="session")
def browser(playwright: Playwright) -> Browser:
    """
    Launch the browser selected in browser_config.py.
    """
    logger.info(
        "Launching browser: %s | Headless: %s",
        browser_config.name,
        browser_config.headless,
    )

    browser_type = getattr(playwright, browser_config.name)

    browser_instance = browser_type.launch(
        headless=browser_config.headless,
        slow_mo=browser_config.slow_mo,
    )

    yield browser_instance

    logger.info("Closing browser: %s", browser_config.name)
    browser_instance.close()


@pytest.fixture(scope="function")
def browser_context(
    browser: Browser,
    request: pytest.FixtureRequest,
) -> BrowserContext:
    """
    Create an isolated browser context for each test.
    Start tracing and retain evidence if the test fails.
    """
    context = browser.new_context(
        viewport={
            "width": browser_config.viewport_width,
            "height": browser_config.viewport_height,
        },
        ignore_https_errors=browser_config.ignore_https_errors,
    )

    context.set_default_timeout(browser_config.timeout)

    context.tracing.start(
        screenshots=True,
        snapshots=True,
        sources=True,
    )

    logger.info("Created browser context for test: %s", request.node.name)

    yield context

    setup_failed = getattr(request.node, "rep_setup", None)
    call_failed = getattr(request.node, "rep_call", None)
    teardown_failed = getattr(request.node, "rep_teardown", None)

    test_failed = any(
        report is not None and report.failed
        for report in (setup_failed, call_failed, teardown_failed)
    )

    safe_test_name = re.sub(
        r"[^A-Za-z0-9_.-]+",
        "_",
        request.node.nodeid,
    )

    if test_failed:
        logger.error("Test failed: %s", request.node.nodeid)

        # Capture a screenshot from the first available page.
        pages = context.pages

        if pages:
            screenshot_path = SCREENSHOT_DIR / f"{safe_test_name}.png"

            try:
                pages[0].screenshot(
                    path=str(screenshot_path),
                    full_page=True,
                )
                logger.info("Failure screenshot saved: %s", screenshot_path)
            except Exception:
                logger.exception("Could not capture failure screenshot")

        trace_path = TRACE_DIR / f"{safe_test_name}.zip"

        try:
            context.tracing.stop(path=str(trace_path))
            logger.info("Failure trace saved: %s", trace_path)
        except Exception:
            logger.exception("Could not save Playwright trace")
    else:
        context.tracing.stop()

    context.close()
    logger.info("Closed browser context for test: %s", request.node.name)


@pytest.fixture(scope="function")
def page(browser_context: BrowserContext) -> Page:
    """
    Create a new page for each test.
    """
    page_instance = browser_context.new_page()

    logger.info("Created new browser page")

    yield page_instance

    logger.info("Browser page fixture completed")


@pytest.fixture(scope="session")
def base_url() -> str:
    """
    Provide the configured application base URL.
    """
    from config.settings import settings

    return settings.base_url


@pytest.fixture(scope="session")
def api_base_url() -> str:
    """
    Provide the configured API base URL.
    """
    from config.settings import settings

    return settings.api_base_url

@pytest.fixture(scope="session")
def browser(playwright: Playwright) -> Browser:
    """Launch and close the configured browser."""

    browser_instance = browser_manager.launch_browser(playwright)

    yield browser_instance

    logger.info("Closing browser")
    browser_instance.close()


@pytest.fixture(scope="function")
def api_client() -> APIClient:
    """
    Provide an isolated API client for each test.
    Close the HTTP session after test execution.
    """
    client = APIClient()

    logger.info("API client fixture created")

    yield client

    client.close()
    logger.info("API client fixture closed")


@pytest.fixture(scope="session")
def login_test_data():
    """Provide login test data to UI tests."""
    return load_test_data("login_data.json")


@pytest.fixture(scope="session")
def csv_login_test_data():
    """Provide CSV login test data."""
    from src.utilities.test_data_reader import load_csv_data

    return load_csv_data("login_data.csv")

@pytest.fixture
def test_data_factory():
    """Provide a TestDataFactory instance to tests."""
    return TestDataFactory()

@pytest.fixture(scope="session")
def response_validator():
    """Provide reusable API response validation."""
    return ResponseValidator()

@pytest.fixture
def user_service(api_client):
    """Provide a user API service."""
    return UserService(api_client)

@pytest.fixture(scope="session")
def schema_validator():
    """Provide reusable JSON schema validation."""
    return SchemaValidator()

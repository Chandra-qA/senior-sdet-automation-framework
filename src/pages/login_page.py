
from playwright.sync_api import Page

from src.pages.base_page import BasePage
from config.logging_config import get_logger

logger = get_logger(__name__)


class LoginPage(BasePage):
    """Page object for the login functionality."""

    LOGIN_EMAIL = '[data-qa="login-email"]'
    LOGIN_PASSWORD = '[data-qa="login-password"]'
    LOGIN_BUTTON = '[data-qa="login-button"]'

    LOGIN_HEADING = "text=Login to your account"
    ERROR_MESSAGE = "text=Your email or password is incorrect!"

    def __init__(self, page: Page):
        super().__init__(page)

    def open(self) -> None:
        self.navigate("https://www.automationexercise.com/login")

    def login(self, email: str, password: str) -> None:
        logger.info("Attempting login")

        self.fill(self.LOGIN_EMAIL, email)
        self.fill(self.LOGIN_PASSWORD, password)
        self.click(self.LOGIN_BUTTON)

    def is_login_page_visible(self) -> bool:
        return self.is_visible(self.LOGIN_HEADING)

    def get_login_error(self) -> str:
        return self.get_text(self.ERROR_MESSAGE)


def test_login_with_invalid_credentials(page):
    page.set_content("""
        <html>
            <head>
                <title>Login Test</title>
            </head>
            <body>
                <h2>Login to your account</h2>

                <input data-qa="login-email" type="email" />
                <input data-qa="login-password" type="password" />
                <button data-qa="login-button">Login</button>

                <p data-qa="login-error" style="display:none;">
                    Your email or password is incorrect!
                </p>

                <script>
                    document.querySelector('[data-qa="login-button"]')
                        .addEventListener('click', () => {
                            document.querySelector('[data-qa="login-error"]')
                                .style.display = 'block';
                        });
                </script>
            </body>
        </html>
    """)

    login_page = LoginPage(page)

    login_page.login("invalid@example.com", "WrongPassword123")

    assert login_page.get_login_error() == (
        "Your email or password is incorrect!"
    )

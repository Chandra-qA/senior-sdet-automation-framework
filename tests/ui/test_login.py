
from src.pages.login_page import LoginPage
from src.utilities.test_data_reader import load_test_data


def test_login_page_elements(page):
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

                <p id="result"></p>

                <script>
                    document.querySelector('[data-qa="login-button"]')
                        .addEventListener('click', () => {
                            document.querySelector('#result').innerText =
                                'Login submitted';
                        });
                </script>
            </body>
        </html>
    """)

    login_page = LoginPage(page)

    assert login_page.is_login_page_visible()

    login_page.login("test@example.com", "TestPassword123")

    assert page.locator("#result").inner_text() == "Login submitted"


def test_login_with_invalid_credentials(page, login_test_data):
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
    invalid_user = login_test_data["invalid_user"]

    login_page.login(
        invalid_user["email"],
        invalid_user["password"]
    )

    assert login_page.get_login_error() == (
        "Your email or password is incorrect!"
    )

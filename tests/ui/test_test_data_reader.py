
import pytest

from src.utilities.test_data_reader import load_csv_data


@pytest.mark.parametrize(
    "login_data",
    load_csv_data("login_data.csv"),
    ids=lambda data: data["test_case"]
)
def test_login_data_driven(page, login_data):
    page.set_content("""
        <html>
            <body>
                <input id="email" type="email">
                <input id="password" type="password">
                <button id="login">Login</button>
                <p id="result"></p>

                <script>
                    document.querySelector("#login")
                        .addEventListener("click", () => {
                            const email =
                                document.querySelector("#email").value;

                            const password =
                                document.querySelector("#password").value;

                            const isValid =
                                email === "valid@example.com" &&
                                password === "ValidPass123";

                            document.querySelector("#result").innerText =
                                isValid ? "success" : "failure";
                        });
                </script>
            </body>
        </html>
    """)

    page.locator("#email").fill(login_data["email"])
    page.locator("#password").fill(login_data["password"])
    page.locator("#login").click()

    actual_result = page.locator("#result").inner_text()

    assert actual_result == login_data["expected_result"]


def test_csv_test_data_loading(csv_login_test_data):
    assert len(csv_login_test_data) == 4

    invalid_login = next(
        row for row in csv_login_test_data
        if row["test_case"] == "invalid_login"
    )

    assert invalid_login["email"] == "invalid@example.com"
    assert invalid_login["expected_result"] == "failure"

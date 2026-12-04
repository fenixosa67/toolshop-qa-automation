import pytest

import config

pytestmark = pytest.mark.api


@pytest.mark.smoke
def test_login_returns_bearer_token(api):
    response = api.login(config.CUSTOMER_EMAIL, config.CUSTOMER_PASSWORD)

    assert response.status_code == 200
    body = response.json()
    assert body["token_type"] == "bearer"
    assert body["access_token"]
    assert body["expires_in"] > 0


def test_me_returns_logged_in_customer(customer_api):
    response = customer_api.me()

    assert response.status_code == 200
    assert response.json()["email"] == config.CUSTOMER_EMAIL


@pytest.mark.parametrize(
    "email, password",
    [
        (config.CUSTOMER_EMAIL, "wrong-password"),
        ("nobody@example.com", "welcome01"),
        ("", ""),
    ],
    ids=["wrong-password", "unknown-email", "empty-fields"],
)
def test_login_with_invalid_credentials_is_rejected(api, email, password):
    response = api.login(email, password)

    assert response.status_code == 401
    assert "access_token" not in response.json()


def test_me_without_token_is_unauthorized(api):
    assert api.me().status_code == 401

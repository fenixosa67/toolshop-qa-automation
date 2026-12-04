import pytest
from playwright.sync_api import expect

import config

pytestmark = pytest.mark.ui


@pytest.mark.smoke
def test_customer_can_log_in(login_page, page):
    login_page.login(config.CUSTOMER_EMAIL, config.CUSTOMER_PASSWORD)

    expect(page).to_have_url(f"{config.BASE_URL}/account")
    expect(login_page.page_title).to_have_text("My account")
    expect(login_page.nav_menu).to_contain_text(config.CUSTOMER_NAME)


def test_wrong_password_shows_error(login_page, page):
    login_page.login(config.CUSTOMER_EMAIL, "wrong-password")

    expect(login_page.error).to_have_text("Invalid email or password")
    expect(page).to_have_url(f"{config.BASE_URL}/auth/login")


def test_empty_form_shows_field_errors(login_page):
    login_page.test_id("login-submit").click()

    expect(login_page.email_error).to_have_text("Email is required")
    expect(login_page.password_error).to_have_text("Password is required")


def test_invalid_email_format_is_flagged(login_page):
    login_page.login("not-an-email", "welcome01")

    expect(login_page.email_error).to_be_visible()


def test_logout_returns_to_sign_in(login_page, page):
    login_page.login(config.CUSTOMER_EMAIL, config.CUSTOMER_PASSWORD)
    login_page.nav_menu.click()
    login_page.test_id("nav-sign-out").click()

    expect(login_page.test_id("nav-sign-in")).to_be_visible()

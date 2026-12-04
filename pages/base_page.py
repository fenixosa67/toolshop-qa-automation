import pytest
from playwright.sync_api import Page

import config

BOT_CHECK_TITLES = ("just a moment", "attention required")


class BasePage:
    path = "/"

    def __init__(self, page: Page):
        self.page = page

    def open(self):
        self.page.goto(config.BASE_URL + self.path)
        self._skip_if_bot_check()
        return self

    def _skip_if_bot_check(self):
        # The site is behind Cloudflare: some networks (e.g. cloud CI runners) get a bot check page instead.
        title = self.page.title()
        print(f"Opened {self.page.url} (title: {title!r})")
        if any(marker in title.lower() for marker in BOT_CHECK_TITLES):
            pytest.skip(f"Cloudflare bot check instead of the site (title: {title!r}); run UI tests locally")

    def test_id(self, value: str):
        return self.page.locator(f"[data-test='{value}']")

    @property
    def nav_menu(self):
        return self.test_id("nav-menu")

    @property
    def cart_badge(self):
        return self.test_id("cart-quantity")

    def go_to_cart(self):
        self.test_id("nav-cart").click()

from playwright.sync_api import Page

import config


class BasePage:
    path = "/"

    def __init__(self, page: Page):
        self.page = page

    def open(self):
        self.page.goto(config.BASE_URL + self.path)
        return self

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

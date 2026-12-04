from pages.base_page import BasePage
from pages.catalog_page import parse_price


class ProductPage(BasePage):
    @property
    def name(self):
        return self.test_id("product-name")

    def unit_price(self) -> float:
        return parse_price(self.test_id("unit-price").inner_text())

    def set_quantity(self, quantity: int):
        self.test_id("quantity").fill(str(quantity))

    def add_to_cart(self):
        self.test_id("add-to-cart").click()

from pages.base_page import BasePage
from pages.catalog_page import parse_price


class CartPage(BasePage):
    path = "/checkout"

    @property
    def titles(self):
        return self.test_id("product-title")

    def wait_loaded(self):
        self.titles.first.wait_for()
        return self

    def lines(self) -> list[dict]:
        rows = []
        for i in range(self.titles.count()):
            rows.append(
                {
                    "title": self.titles.nth(i).inner_text().strip(),
                    "quantity": int(self.test_id("product-quantity").nth(i).input_value()),
                    "price": parse_price(self.test_id("product-price").nth(i).inner_text()),
                    "line_total": parse_price(self.test_id("line-price").nth(i).inner_text()),
                }
            )
        return rows

    def total(self) -> float:
        return parse_price(self.test_id("cart-total").inner_text())

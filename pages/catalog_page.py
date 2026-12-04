from playwright.sync_api import expect

from pages.base_page import BasePage


def parse_price(text: str) -> float:
    return float(text.strip().lstrip("$").replace(",", ""))


def _is_product_list(response) -> bool:
    # Product list or search call with a JSON body (skips preflight and empty/aborted responses).
    if "/products" not in response.url or response.request.method not in ("GET", "QUERY"):
        return False
    try:
        return "data" in response.json()
    except Exception:
        return False


class CatalogPage(BasePage):
    path = "/"

    @property
    def product_names(self):
        return self.test_id("product-name")

    @property
    def product_prices(self):
        return self.test_id("product-price")

    def open(self):
        super().open()
        self.product_names.first.wait_for()
        # Let the initial catalog requests settle so they are not mistaken for a sort/search reload.
        self.page.wait_for_load_state("networkidle")
        return self

    def _wait_for_reload(self, action):
        # The grid re-renders after search, sort and filters: wait for the API call to finish.
        # Note: the frontend fetches products with the HTTP QUERY method, not GET.
        with self.page.expect_response(_is_product_list) as response_info:
            action()
        data = response_info.value.json()["data"]
        # The response arrives before Angular re-renders the grid: wait until the grid shows it.
        if data:
            expect(self.product_names.first).to_have_text(data[0]["name"])
        else:
            expect(self.product_names).to_have_count(0)

    def search(self, query: str):
        self.test_id("search-query").fill(query)
        self._wait_for_reload(lambda: self.test_id("search-submit").click())

    def sort_by(self, value: str):
        self._wait_for_reload(lambda: self.test_id("sort").select_option(value))

    def filter_by_category(self, name: str):
        self._wait_for_reload(lambda: self.page.get_by_label(name, exact=True).check())

    def names(self) -> list[str]:
        return [n.strip() for n in self.product_names.all_inner_texts()]

    def prices(self) -> list[float]:
        return [parse_price(p) for p in self.product_prices.all_inner_texts()]

    def open_product(self, name: str):
        self.product_names.filter(has_text=name).first.click()

import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.ui


@pytest.mark.smoke
def test_add_product_updates_cart_badge(product_page, in_stock_product):
    product = product_page(in_stock_product["id"])

    product.set_quantity(3)
    product.add_to_cart()

    expect(product.cart_badge).to_have_text("3")


def test_cart_line_total_equals_price_times_quantity(product_page, cart_page, in_stock_product):
    product = product_page(in_stock_product["id"])
    unit_price = product.unit_price()
    product.set_quantity(3)
    product.add_to_cart()
    expect(product.cart_badge).to_have_text("3")

    product.go_to_cart()
    lines = cart_page.wait_loaded().lines()

    assert len(lines) == 1
    line = lines[0]
    assert line["title"] == in_stock_product["name"]
    assert line["quantity"] == 3
    assert line["price"] == unit_price
    assert line["line_total"] == pytest.approx(unit_price * 3)
    assert cart_page.total() == pytest.approx(line["line_total"])


def test_product_page_matches_api(product_page, in_stock_product):
    product = product_page(in_stock_product["id"])

    expect(product.name).to_have_text(in_stock_product["name"])
    assert product.unit_price() == in_stock_product["price"]

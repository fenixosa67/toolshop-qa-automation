import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.ui


@pytest.mark.smoke
def test_catalog_shows_products_with_prices(catalog):
    assert len(catalog.names()) > 0
    assert len(catalog.prices()) == len(catalog.names())
    assert all(price > 0 for price in catalog.prices())


def test_search_shows_only_matching_products(catalog):
    catalog.search("pliers")

    expect(catalog.test_id("search-term")).to_have_text("pliers")
    names = catalog.names()
    assert names
    assert all("pliers" in name.lower() for name in names)
    expect(catalog.test_id("search-result-count")).to_contain_text(f"{len(names)} products found")


def test_search_without_matches_shows_empty_state(catalog):
    catalog.test_id("search-query").fill("zzz-no-such-tool")
    catalog.test_id("search-submit").click()

    expect(catalog.test_id("no-results")).to_have_text("There are no products found.")
    expect(catalog.product_names).to_have_count(0)


def test_filter_by_subcategory_matches_api(catalog, api):
    hand_tools = next(c for c in api.categories_tree().json() if c["slug"] == "hand-tools")
    hammer = next(s for s in hand_tools["sub_categories"] if s["slug"] == "hammer")
    expected = {p["name"] for p in api.products(by_category=hammer["id"]).json()["data"]}

    catalog.filter_by_category("Hammer")

    assert expected
    assert set(catalog.names()) == expected


@pytest.mark.parametrize(
    "option, descending",
    [("price,asc", False), ("price,desc", True)],
    ids=["price-low-high", "price-high-low"],
)
def test_sort_by_price(catalog, option, descending):
    catalog.sort_by(option)

    prices = catalog.prices()
    assert prices == sorted(prices, reverse=descending)


def test_sort_by_name_z_to_a(catalog):
    catalog.sort_by("name,desc")

    names = catalog.names()
    assert names == sorted(names, key=str.lower, reverse=True)


def test_ui_prices_match_api(catalog, api):
    """Cross-check: the first catalog page in the browser shows the same names and prices as the API."""
    api_products = {p["name"]: p["price"] for p in api.products(page=1).json()["data"]}

    ui_products = dict(zip(catalog.names(), catalog.prices()))

    assert ui_products == api_products

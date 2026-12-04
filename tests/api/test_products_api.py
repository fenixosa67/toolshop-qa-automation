import pytest

pytestmark = pytest.mark.api

PRODUCT_FIELDS = {"id", "name", "description", "price", "in_stock", "brand", "category"}


@pytest.mark.smoke
def test_product_list_is_paginated(api):
    response = api.products(page=1)

    assert response.status_code == 200
    body = response.json()
    assert body["current_page"] == 1
    assert 0 < len(body["data"]) <= body["per_page"]
    assert body["last_page"] == -(-body["total"] // body["per_page"])  # ceil division


def test_every_product_has_required_fields_and_positive_price(api):
    products = api.products(page=1).json()["data"]

    for product in products:
        assert PRODUCT_FIELDS <= product.keys(), product["name"]
        assert product["price"] > 0, product["name"]


def test_pages_do_not_overlap(api):
    first = {p["id"] for p in api.products(page=1).json()["data"]}
    second = {p["id"] for p in api.products(page=2).json()["data"]}

    assert first.isdisjoint(second)


def test_page_after_last_is_empty_not_error(api):
    last_page = api.products(page=1).json()["last_page"]

    response = api.products(page=last_page + 1)

    assert response.status_code == 200
    assert response.json()["data"] == []


def test_product_details_match_list_entry(api):
    listed = api.products(page=1).json()["data"][0]

    response = api.product(listed["id"])

    assert response.status_code == 200
    details = response.json()
    assert details["name"] == listed["name"]
    assert details["price"] == listed["price"]


def test_unknown_product_returns_404(api):
    response = api.product("00000000000000000000000000")

    assert response.status_code == 404


@pytest.mark.parametrize("direction", ["asc", "desc"])
def test_sort_by_price(api, direction):
    prices = [p["price"] for p in api.products(sort=f"price,{direction}").json()["data"]]

    assert prices == sorted(prices, reverse=direction == "desc")


def test_sort_by_name_ascending(api):
    names = [p["name"] for p in api.products(sort="name,asc").json()["data"]]

    assert names == sorted(names, key=str.lower)


@pytest.mark.parametrize("query", ["pliers", "hammer", "saw"])
def test_search_returns_only_matching_products(api, query):
    body = api.search(query).json()

    assert body["total"] > 0
    for product in body["data"]:
        assert query in product["name"].lower()


def test_search_without_matches_returns_empty_list(api):
    response = api.search("zzz-no-such-tool")

    assert response.status_code == 200
    assert response.json()["total"] == 0


def test_filter_by_subcategory_returns_only_that_subcategory(api):
    hand_tools = next(c for c in api.categories_tree().json() if c["slug"] == "hand-tools")
    hammer = next(s for s in hand_tools["sub_categories"] if s["slug"] == "hammer")

    products = api.products(by_category=hammer["id"]).json()["data"]

    assert products
    for product in products:
        assert product["category"]["id"] == hammer["id"], product["name"]

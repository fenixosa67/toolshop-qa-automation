import pytest

pytestmark = pytest.mark.api


def items(api, cart_id):
    return api.cart(cart_id).json()["cart_items"]


@pytest.mark.smoke
def test_add_product_to_cart(api, cart_id, in_stock_product):
    response = api.add_to_cart(cart_id, in_stock_product["id"], 2)

    assert response.status_code == 200
    cart_items = items(api, cart_id)
    assert len(cart_items) == 1
    assert cart_items[0]["product_id"] == in_stock_product["id"]
    assert cart_items[0]["quantity"] == 2


def test_adding_same_product_again_does_not_duplicate_line(api, cart_id, in_stock_product):
    api.add_to_cart(cart_id, in_stock_product["id"], 1)
    api.add_to_cart(cart_id, in_stock_product["id"], 1)

    assert len(items(api, cart_id)) == 1


def test_update_quantity(api, cart_id, in_stock_product):
    api.add_to_cart(cart_id, in_stock_product["id"], 1)

    response = api.update_quantity(cart_id, in_stock_product["id"], 5)

    assert response.status_code == 200
    assert items(api, cart_id)[0]["quantity"] == 5


def test_remove_product_from_cart(api, cart_id, in_stock_product):
    api.add_to_cart(cart_id, in_stock_product["id"], 1)

    response = api.remove_from_cart(cart_id, in_stock_product["id"])

    assert response.status_code == 204
    assert items(api, cart_id) == []


def test_unknown_cart_returns_404(api):
    assert api.cart("00000000000000000000000000").status_code == 404


@pytest.mark.parametrize(
    "quantity, message",
    [
        (0, "must be at least 1"),
        (-1, "must be at least 1"),
        ("abc", "must be an integer"),
        (1.5, "must be an integer"),
    ],
    ids=["zero", "negative", "string", "fraction"],
)
def test_invalid_quantity_is_rejected_with_validation_error(api, cart_id, in_stock_product, quantity, message):
    response = api.add_to_cart(cart_id, in_stock_product["id"], quantity)

    assert response.status_code == 422
    assert message in response.json()["errors"]["quantity"][0]
    assert items(api, cart_id) == []


def test_unknown_product_is_rejected(api, cart_id):
    response = api.add_to_cart(cart_id, "00000000000000000000000000", 1)

    assert response.status_code == 422
    assert "product_id" in response.json()["errors"]


def test_update_quantity_to_zero_is_rejected(api, cart_id, in_stock_product):
    api.add_to_cart(cart_id, in_stock_product["id"], 2)

    response = api.update_quantity(cart_id, in_stock_product["id"], 0)

    assert response.status_code == 422
    assert items(api, cart_id)[0]["quantity"] == 2


@pytest.mark.known_bug
@pytest.mark.xfail(reason="BUG-01: out-of-stock product can be added to the cart", strict=True)
def test_out_of_stock_product_cannot_be_added(api, cart_id, out_of_stock_product):
    api.add_to_cart(cart_id, out_of_stock_product["id"], 1)

    assert items(api, cart_id) == []

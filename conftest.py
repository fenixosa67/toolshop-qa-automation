import pytest

import config
from api.toolshop_client import ToolshopClient
from pages.cart_page import CartPage
from pages.catalog_page import CatalogPage
from pages.login_page import LoginPage
from pages.product_page import ProductPage


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {**browser_context_args, "viewport": {"width": 1440, "height": 900}, "locale": "en-US"}


@pytest.fixture(autouse=True)
def _default_timeout(request):
    if "page" in request.fixturenames:
        request.getfixturevalue("page").set_default_timeout(config.TIMEOUT_MS)


# --- API ---

@pytest.fixture
def api() -> ToolshopClient:
    return ToolshopClient()


@pytest.fixture
def customer_api() -> ToolshopClient:
    client = ToolshopClient()
    client.authorize(config.CUSTOMER_EMAIL, config.CUSTOMER_PASSWORD)
    return client


@pytest.fixture
def cart_id(api) -> str:
    return api.create_cart()


@pytest.fixture(scope="session")
def in_stock_product() -> dict:
    """First in-stock product from the catalog: test data comes from the API, not hardcoded."""
    client = ToolshopClient()
    for page_no in range(1, 4):
        for product in client.products(page=page_no).json()["data"]:
            if product["in_stock"] and not product["is_rental"]:
                return product
    pytest.fail("No in-stock product found in the first 3 catalog pages")


@pytest.fixture(scope="session")
def out_of_stock_product() -> dict:
    client = ToolshopClient()
    for page_no in range(1, 7):
        for product in client.products(page=page_no).json()["data"]:
            if not product["in_stock"]:
                return product
    pytest.skip("Catalog has no out-of-stock products right now")


# --- UI ---

@pytest.fixture
def catalog(page) -> CatalogPage:
    return CatalogPage(page).open()


@pytest.fixture
def login_page(page) -> LoginPage:
    return LoginPage(page).open()


@pytest.fixture
def product_page(page):
    def _open(product_id: str) -> ProductPage:
        product = ProductPage(page)
        product.path = f"/product/{product_id}"
        product.open()
        product.name.wait_for()
        return product

    return _open


@pytest.fixture
def cart_page(page) -> CartPage:
    return CartPage(page)

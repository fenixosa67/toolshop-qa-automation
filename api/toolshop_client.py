"""Thin wrapper over the Toolshop REST API used by the API tests."""

import requests

import config


class ToolshopClient:
    def __init__(self, base_url: str = config.API_URL, timeout: int = 20):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({"Accept": "application/json"})

    def _url(self, path: str) -> str:
        return f"{self.base_url}/{path.lstrip('/')}"

    def get(self, path: str, **kwargs) -> requests.Response:
        return self.session.get(self._url(path), timeout=self.timeout, **kwargs)

    def post(self, path: str, **kwargs) -> requests.Response:
        return self.session.post(self._url(path), timeout=self.timeout, **kwargs)

    def put(self, path: str, **kwargs) -> requests.Response:
        return self.session.put(self._url(path), timeout=self.timeout, **kwargs)

    def delete(self, path: str, **kwargs) -> requests.Response:
        return self.session.delete(self._url(path), timeout=self.timeout, **kwargs)

    # --- auth ---
    def login(self, email: str, password: str) -> requests.Response:
        return self.post("/users/login", json={"email": email, "password": password})

    def authorize(self, email: str, password: str) -> None:
        response = self.login(email, password)
        response.raise_for_status()
        token = response.json()["access_token"]
        self.session.headers["Authorization"] = f"Bearer {token}"

    def me(self) -> requests.Response:
        return self.get("/users/me")

    # --- catalog ---
    def products(self, **params) -> requests.Response:
        return self.get("/products", params=params)

    def product(self, product_id: str) -> requests.Response:
        return self.get(f"/products/{product_id}")

    def search(self, query: str) -> requests.Response:
        return self.get("/products/search", params={"q": query})

    def categories(self) -> requests.Response:
        return self.get("/categories")

    def categories_tree(self) -> requests.Response:
        return self.get("/categories/tree")

    def brands(self) -> requests.Response:
        return self.get("/brands")

    # --- cart ---
    def create_cart(self) -> str:
        response = self.post("/carts")
        response.raise_for_status()
        return response.json()["id"]

    def add_to_cart(self, cart_id: str, product_id: str, quantity) -> requests.Response:
        return self.post(f"/carts/{cart_id}", json={"product_id": product_id, "quantity": quantity})

    def cart(self, cart_id: str) -> requests.Response:
        return self.get(f"/carts/{cart_id}")

    def update_quantity(self, cart_id: str, product_id: str, quantity) -> requests.Response:
        return self.put(f"/carts/{cart_id}/product/quantity", json={"product_id": product_id, "quantity": quantity})

    def remove_from_cart(self, cart_id: str, product_id: str) -> requests.Response:
        return self.delete(f"/carts/{cart_id}/product/{product_id}")

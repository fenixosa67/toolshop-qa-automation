# Bug reports

## BUG-01: Out-of-stock product can be added to the cart

| Field | Value |
|---|---|
| Severity | Major |
| Priority | High |
| Component | Cart (UI and API) |
| Environment | practicesoftwaretesting.com, Chrome (Playwright Chromium), Windows 11 |
| Found by | `tests/api/test_cart_api.py::test_out_of_stock_product_cannot_be_added` (xfail) |

**Preconditions:** the catalog has a product with `in_stock: false`, for example "Combination Pliers" (marked "Out of stock" on its card).

**Steps (UI):**
1. Open the home page and click "Combination Pliers" (card shows "Out of stock").
2. Click "Add to cart".
3. Open the cart.

**Steps (API):**
1. `POST /carts` → cart id.
2. `POST /carts/{id}` with `{"product_id": "<id of an out-of-stock product>", "quantity": 1}`.
3. `GET /carts/{id}`.

**Expected result:** "Add to cart" is disabled for an out-of-stock product; the API rejects the request (e.g. 422 "Product is out of stock") and the cart stays empty.

**Actual result:** the "Add to cart" button is active, the cart badge increases, and the item is in the cart. The API answers `200 {"result": "item added or updated"}` and the item appears in `cart_items`.

**Impact:** customers can order goods that can't be shipped, which leads to cancelled orders and support requests.

---

## Note: validation errors depend on the `Accept` header (not a bug)

While exploring the cart API, invalid quantities (`0`, `-1`, `"abc"`) returned `404 {"message": "Resource not found"}`. Before filing it, I rechecked with the `Accept: application/json` header: the API then returns the correct `422` with field errors (`"The quantity field must be at least 1."`). Without the header Laravel treats the request as a form submission and redirects instead of answering with JSON.

Conclusion: expected framework behaviour, not a defect. The API client in this project always sends `Accept: application/json`, and TC-23 checks the 422 response.

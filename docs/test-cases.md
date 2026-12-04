# Test cases

Priority: **H** high, **M** medium, **L** low. Every case is automated; the test name is in the last column.

## Authentication
| ID | Case | Steps | Expected result | P | Test |
|---|---|---|---|---|---|
| TC-01 | Login with valid credentials (UI) | Open /auth/login, enter the demo customer, click Login | Redirect to /account, title "My account", user name in the menu | H | `test_customer_can_log_in` |
| TC-02 | Wrong password (UI) | Enter a valid email and a wrong password | "Invalid email or password", user stays on /auth/login | H | `test_wrong_password_shows_error` |
| TC-03 | Empty form (UI) | Click Login with empty fields | "Email is required", "Password is required" | M | `test_empty_form_shows_field_errors` |
| TC-04 | Invalid email format (UI) | Enter `not-an-email` | Email field error is shown | M | `test_invalid_email_format_is_flagged` |
| TC-05 | Logout (UI) | Log in, open the user menu, click Sign out | "Sign in" link is shown again | M | `test_logout_returns_to_sign_in` |
| TC-06 | Login returns a token (API) | `POST /users/login` with valid credentials | 200, `token_type=bearer`, non-empty token, `expires_in > 0` | H | `test_login_returns_bearer_token` |
| TC-07 | Invalid credentials (API) | Wrong password / unknown email / empty body | 401, no token | H | `test_login_with_invalid_credentials_is_rejected` |
| TC-08 | Current user (API) | `GET /users/me` with and without a token | 200 with the customer's email / 401 | H | `test_me_returns_logged_in_customer`, `test_me_without_token_is_unauthorized` |

## Catalog, search, sorting, filters
| ID | Case | Steps | Expected result | P | Test |
|---|---|---|---|---|---|
| TC-09 | Catalog is shown (UI) | Open the home page | Product cards with names and positive prices | H | `test_catalog_shows_products_with_prices` |
| TC-10 | UI matches API (UI) | Compare page 1 in the browser with `GET /products?page=1` | Same names and prices | M | `test_ui_prices_match_api` |
| TC-11 | Search (UI) | Search "pliers" | Only matching products, "Searched for: pliers", correct count | H | `test_search_shows_only_matching_products` |
| TC-12 | Search without results (UI) | Search a non-existent term | "There are no products found.", no cards | M | `test_search_without_matches_shows_empty_state` |
| TC-13 | Sort by price (UI, API) | Sort Low-High and High-Low | Prices are in the selected order | M | `test_sort_by_price` |
| TC-14 | Sort by name (UI, API) | Sort Z-A (UI), A-Z (API) | Names are in the selected order | L | `test_sort_by_name_z_to_a`, `test_sort_by_name_ascending` |
| TC-15 | Filter by category (UI, API) | Select the "Hammer" category | Only products of that category; UI shows the same set as the API | M | `test_filter_by_subcategory_matches_api`, `test_filter_by_subcategory_returns_only_that_subcategory` |
| TC-16 | Pagination (API) | Request pages 1, 2 and last+1 | `last_page = ceil(total / per_page)`, pages don't overlap, page after the last is empty with 200 | M | `test_product_list_is_paginated`, `test_pages_do_not_overlap`, `test_page_after_last_is_empty_not_error` |
| TC-17 | Product details (API) | `GET /products/{id}` for a listed and an unknown id | Same data as in the list / 404 | M | `test_product_details_match_list_entry`, `test_unknown_product_returns_404` |
| TC-18 | Search (API) | Search "pliers", "hammer", "saw" and a non-existent term | Only matches / empty list with 200 | M | `test_search_returns_only_matching_products`, `test_search_without_matches_returns_empty_list` |

## Cart
| ID | Case | Steps | Expected result | P | Test |
|---|---|---|---|---|---|
| TC-19 | Add to cart (UI) | Open an in-stock product, set quantity 3, click Add to cart | Cart badge shows 3 | H | `test_add_product_updates_cart_badge` |
| TC-20 | Cart totals (UI) | Add 3 items, open the cart | Line total = unit price × 3, cart total = line total | H | `test_cart_line_total_equals_price_times_quantity` |
| TC-21 | Product page matches API (UI) | Open a product page | Name and price as in the API | M | `test_product_page_matches_api` |
| TC-22 | Add, re-add, update, remove (API) | `POST /carts/{id}`, `PUT .../quantity`, `DELETE .../product/{id}` | Item added once, quantity updated, cart empty after delete (204) | H | `test_add_product_to_cart`, `test_adding_same_product_again_does_not_duplicate_line`, `test_update_quantity`, `test_remove_product_from_cart` |
| TC-23 | Invalid quantity (API) | Add with quantity 0, -1, "abc", 1.5 | 422 with a field error, cart stays empty | H | `test_invalid_quantity_is_rejected_with_validation_error` |
| TC-24 | Invalid product / cart (API) | Unknown `product_id`, unknown cart id, update quantity to 0 | 422 / 404 / 422, existing quantity unchanged | M | `test_unknown_product_is_rejected`, `test_unknown_cart_returns_404`, `test_update_quantity_to_zero_is_rejected` |
| TC-25 | Out-of-stock product (API) | Add a product with `in_stock: false` | Item is not added | H | `test_out_of_stock_product_cannot_be_added` (**BUG-01**) |

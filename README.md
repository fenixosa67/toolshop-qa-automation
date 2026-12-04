# Toolshop QA Automation

[![tests](https://github.com/fenixosa67/toolshop-qa-automation/actions/workflows/tests.yml/badge.svg)](https://github.com/fenixosa67/toolshop-qa-automation/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-2EAD33?logo=playwright&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-0A9EDC?logo=pytest&logoColor=white)

UI and API test automation for [Toolshop](https://practicesoftwaretesting.com), a public demo e-commerce store (Angular frontend + Laravel REST API).

**48 automated tests:** 32 API + 16 UI, covering authentication, catalog, search, sorting, filters and cart. Includes a test plan, 25 test cases and a bug report for a defect found while testing.

## What's inside

| | |
|---|---|
| **API tests** | `requests` client, status codes, response schema, pagination, business rules, negative cases and boundary values (quantity 0, -1, 1.5, "abc") |
| **UI tests** | Playwright + pytest, Page Object Model, stable `data-test` locators, no `sleep` |
| **UI ↔ API checks** | UI tests take expected data from the API: names, prices and filter results must match |
| **Known bugs** | kept as `xfail(strict=True)` and linked to the bug report: the run stays green, and the test fails as soon as the bug is fixed |
| **CI** | GitHub Actions: API and UI jobs in parallel, HTML reports, screenshots and Playwright traces on failure, weekly scheduled run. The site's Cloudflare bot check blocks browsers on cloud CI runners, so in CI the UI tests detect it and are skipped with that reason; they run locally |
| **Docs** | [test plan](docs/test-plan.md) · [test cases](docs/test-cases.md) · [bug reports](docs/bug-reports.md) |

## Found while testing

- **BUG-01 (Major):** an out-of-stock product can be added to the cart, both in the UI and through the API. [Report](docs/bug-reports.md#bug-01-out-of-stock-product-can-be-added-to-the-cart)
- A suspected bug that turned out not to be one: the cart API returned 404 for an invalid quantity, but only without the `Accept: application/json` header; with it, the API correctly answers 422. [Details](docs/bug-reports.md#note-validation-errors-depend-on-the-accept-header-not-a-bug)
- CI note: on GitHub Actions every UI test first timed out. I added a check that logs the page title and found that Cloudflare answers cloud runners with a "Just a moment..." bot check instead of the site (the API is not behind Cloudflare, so API tests pass there). UI tests now skip with this reason in CI instead of failing on timeouts.
- Debugging note: the frontend fetches products with the HTTP `QUERY` method, not `GET`. UI tests wait for that response and then for the grid to re-render, which removed flaky sorting checks.

## Project structure

```
api/toolshop_client.py   REST client (auth, catalog, cart)
pages/                   Page Objects: login, catalog, product, cart
tests/api/               auth, products, cart
tests/ui/                login, catalog, cart
conftest.py              fixtures: API clients, test data from the API, pages
config.py                URLs and demo account (overridable with env variables)
docs/                    test plan, test cases, bug reports
.github/workflows/       CI
```

## Run locally

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows; on macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium

pytest                          # all tests
pytest -m api                   # API only
pytest -m ui --headed           # UI in a visible browser
pytest -m smoke                 # critical path
pytest --html=reports/report.html --self-contained-html
```

The tests use the public demo account published on the Toolshop site. URLs and credentials can be overridden with `BASE_URL`, `API_URL`, `CUSTOMER_EMAIL` and `CUSTOMER_PASSWORD`.

## Author

**Kirill Rybalchenko**, QA Engineer · [LinkedIn](https://www.linkedin.com/in/kirill-rybalchenko/) · [Telegram](https://t.me/FenixXk)

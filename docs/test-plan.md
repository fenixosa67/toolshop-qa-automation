# Test plan: Toolshop (Practice Software Testing)

## Object of testing
[Toolshop](https://practicesoftwaretesting.com) is a public demo e-commerce store for tools with an Angular frontend and a Laravel REST API ([api.practicesoftwaretesting.com](https://api.practicesoftwaretesting.com)).

## Scope
| Area | UI | API |
|---|---|---|
| Authentication: login, logout, validation, token, `/users/me` | ✅ | ✅ |
| Catalog: list, pagination, product details, 404 | ✅ | ✅ |
| Search: matches, result count, empty state | ✅ | ✅ |
| Sorting by price and name | ✅ | ✅ |
| Filtering by category | ✅ | ✅ |
| Cart: add, quantity, line total, total, update, remove | ✅ | ✅ |
| Cart validation: invalid quantity and product | | ✅ |
| UI vs API consistency (names, prices, filter results) | ✅ | |

Out of scope: checkout and payment, registration, admin panel, localization, performance and security testing.

## Approach
- **API tests** (`requests` + `pytest`): status codes, response schema, business rules, negative cases. Fast, so they cover most of the checks.
- **UI tests** (Playwright + `pytest`, Page Object Model): critical user flows and what the user sees: texts, totals, empty states.
- **Cross-checks:** UI tests take expected data from the API instead of hardcoding it, so they keep working when the demo catalog changes.
- **Known bugs** are kept as `xfail(strict=True)` tests linked to [bug-reports.md](bug-reports.md): the run stays green, and the test fails loudly as soon as the bug is fixed.
- Test techniques: equivalence partitioning and boundary values (quantity 0, -1, 1, 1.5, "abc"), positive and negative scenarios, data consistency checks.

## Environment
- Python 3.12, pytest, Playwright (Chromium), requests
- Windows 11 locally, Ubuntu in GitHub Actions
- Public demo account `customer@practicesoftwaretesting.com` (published on the site)

## Entry / exit criteria
- Entry: the site and the API respond with 200.
- Exit: all tests pass except documented known bugs; every new bug has a report.

## Risks
- The demo site is shared and changes over time: tests rely on `data-test` attributes and read test data from the API.
- The site is not under our control: a weekly scheduled CI run catches changes.
- The frontend is behind Cloudflare, which shows a bot check to browsers on cloud CI runners. UI tests detect this page and skip with the reason, so in CI only the API suite gives real results; UI tests are run locally.

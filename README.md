# qa-automation-samples

[![tests](https://github.com/illya-sky/qa-automation-samples/actions/workflows/tests.yml/badge.svg)](https://github.com/illya-sky/qa-automation-samples/actions/workflows/tests.yml)

Sample UI and API tests I wrote against the public practice shop at [saucedemo.com](https://www.saucedemo.com) and the [JSONPlaceholder](https://jsonplaceholder.typicode.com) API. Both suites run on every push via GitHub Actions.

Mirrors the code snippets on the Automation page of my portfolio: https://illya-hrynyuk.vercel.app/automation

- Author: Illya Hrynyuk, QA Engineer / SDET
- Portfolio: https://illya-hrynyuk.vercel.app
- LinkedIn: https://linkedin.com/in/illya-hrynyuk

## What's inside

```
tests/
  cart.spec.ts         Playwright + TypeScript. Login and cart flow (TC-01, TC-02, TC-04)
  test_checkout.py     Pytest + Playwright (Python) with page objects. Full checkout (TC-08)
  test_api_posts.py    Pytest + requests. CRUD against JSONPlaceholder
.github/workflows/
  tests.yml            Both suites, Ubuntu, Node 22 and Python 3.12, chromium only
playwright.config.ts   Retries in CI, HTML and github reporters, trace on failure
pytest.ini             Markers: ui, api
```

Test case IDs (TC-xx) and the traceability line to each UI test are documented on the Manual QA page of the portfolio: https://illya-hrynyuk.vercel.app/manual

## Stack

- Playwright 1.49 with TypeScript
- Pytest 8 with pytest-playwright and requests
- Node 22, Python 3.12
- GitHub Actions, Ubuntu runners

## Running locally

### TypeScript suite (Playwright)

```bash
npm install
npx playwright install --with-deps chromium
npm test
```

Open the HTML report after a run:

```bash
npx playwright show-report
```

The config declares chromium, firefox and webkit projects. CI runs chromium only for speed, locally you can run all three:

```bash
npx playwright test
```

### Python suite (Pytest + Playwright)

```bash
python -m venv .venv
. .venv/Scripts/activate        # on Windows
# source .venv/bin/activate     # on macOS/Linux
pip install -r requirements.txt
playwright install --with-deps chromium
pytest -v --browser chromium
```

### API-only subset

```bash
pytest tests/test_api_posts.py -v
```

No Playwright install needed for this one, it only uses `requests`.

## CI

The `tests` workflow runs both suites in parallel on every push and every pull request.

- `playwright-ts` job: Node 22, `npm ci`, chromium, uploads `playwright-report` on failure.
- `pytest` job: Python 3.12, chromium, `--tracing retain-on-failure`, uploads `test-results` on failure.

Artifacts are visible on the Actions tab of a failing run, with the Playwright trace viewer for step-by-step replay.

## How I write the tests

- Page Object for UI tests, so a changed screen means one fix, not fifty.
- Pytest fixtures for login, test data and clean browser sessions (`pytest-playwright` gives a fresh `page` per test).
- Stable locators: `data-test` attributes and roles before long XPath.
- Every test is independent and can run alone or in parallel.
- API calls for setup and fast checks, UI only for real user flows.
- Headless runs in CI on every push, screenshots and traces on failure.
- Flaky tests are fixed or quarantined, not retried forever. The two retries in CI are for infra flake, not for hiding bad tests.

## Notes

- `saucedemo.com` and `jsonplaceholder.typicode.com` are public demo services made for testing practice. None of this is client code.
- I use ChatGPT and Claude to draft cases and first versions, then review every locator, assertion and wait against the real app before anything lands here.

## License

MIT

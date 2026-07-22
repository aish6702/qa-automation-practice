# QA Automation Practice Project

A hands-on practice project built specifically to prepare for **QA Automation Engineer** roles requiring **Selenium, Cypress, and Postman**.

Two real, public test targets are used so everything here is runnable and reproducible:
- **UI testing** → [saucedemo.com](https://www.saucedemo.com/) (official Selenium/Cypress practice e-commerce site)
- **API testing** → [reqres.in](https://reqres.in) (public REST API for testing)

---

## Project Structure

```
qa-automation-practice/
├── selenium_tests/
│   └── test_saucedemo.py          # Selenium + Pytest suite
├── cypress_tests/
│   └── saucedemo.cy.js            # Cypress suite (same coverage, JS)
├── postman/
│   └── QA_Practice_API.postman_collection.json   # Postman API test collection
└── README.md
```

---

## 1. Selenium Suite (Python + Pytest)

**What it covers:**
- Valid login
- Invalid password (negative test)
- Locked out user (negative test)
- Empty credentials validation
- Add single/multiple items to cart
- Full checkout flow (login → cart → checkout → order confirmation)
- Remove item from cart

**Setup:**
```bash
pip install selenium pytest webdriver-manager
```

**Run:**
```bash
cd selenium_tests
pytest test_saucedemo.py -v
```

---

## 2. Cypress Suite (JavaScript)

Same test coverage as Selenium, written in Cypress — useful to show you can work across both frameworks (a common ask in JDs like the one you applied for).

**Setup:**
```bash
npm init -y
npm install cypress --save-dev
```

Place `saucedemo.cy.js` inside `cypress/e2e/` after running `npx cypress open` once (it scaffolds the folder structure).

**Run:**
```bash
npx cypress open     # interactive
npx cypress run      # headless / CI mode
```

---

## 3. Postman Collection (API Testing)

**What it covers:**
- GET with query params + schema validation
- GET for a non-existent resource (404 handling)
- POST to create a resource + response validation
- PUT to update a resource
- DELETE + status code validation
- Negative test: registration with missing required field

**Setup:**
1. Open Postman → Import → select `QA_Practice_API.postman_collection.json`
2. Run individual requests, or use **Collection Runner** to run all at once and see a pass/fail report

---

## Skills This Project Demonstrates (mapped to your JD)

| Required Skill | Where it's shown |
|---|---|
| Selenium | Full `test_saucedemo.py` suite — locators, waits, assertions, negative testing |
| Cypress | `saucedemo.cy.js` — same scenarios, modern JS framework syntax |
| Postman | Full CRUD + negative test collection with `pm.test()` assertions |
| QA Automation (general) | End-to-end test design: positive + negative cases, test data setup, CI-readiness (headless mode noted) |

---

## Suggested Next Steps to Level This Up

- Add a **GitHub Actions workflow** (`.github/workflows/tests.yml`) to run Selenium/Cypress tests automatically on push — shows CI/CD awareness, which most QA Automation JDs ask about.
- Add a **Page Object Model (POM)** refactor of the Selenium suite — very commonly asked about in interviews ("Have you used POM?").
- Add **Newman** (Postman's CLI runner) to run the Postman collection from command line/CI: `npm install -g newman` then `newman run QA_Practice_API.postman_collection.json`.

---

## Interview Talking Points

When asked "tell me about a project you've worked on," you can say:

> "I built a practice automation suite covering both UI and API testing. On the UI side, I used Selenium with Pytest and also Cypress to test a full e-commerce flow — login, cart, and checkout — including negative test cases like locked-out users and invalid credentials. On the API side, I used Postman to test CRUD operations against a REST API, writing assertions for status codes, response schema, and response time. I structured it so it could be extended with CI/CD and Page Object Model."

This answer hits: cross-framework knowledge, positive + negative testing mindset, API + UI coverage, and CI/CD awareness — all things interviewers commonly probe for in QA Automation Engineer interviews.

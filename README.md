# Adactin Hotel App – Playwright (JavaScript) Automation Framework

UI + API test automation framework built with **Playwright + JavaScript**, following the Page Object Model,
JSON data-driven testing, hooks, a utilities layer, Allure reporting, Docker and a Jenkins pipeline.

- **UI under test:** https://adactinhotelapp.com/
- **API under test:** https://api-testing-postman.vercel.app/ (Users REST API, Swagger)
- **Test cases:** 20 (12 UI + 8 API)

## Folder structure
```
pages/        Page Object classes (BasePage + one class per page: locators + actions)
fixtures/     testSetup.js – hooks (auto fixture opens the URL, afterEach takes screenshots)
utilities/    screenshot.js, waits.js, logger.js, apiHelper.js (schema + response time)
testdata/     JSON test data (login, search, booking, API data, JSON schema)
tests/ui/     UI test scripts (login, search, select, book, navigation/logout)
tests/api/    API test scripts (GET, POST, PATCH, PUT, DELETE)
playwright.config.js   reporters (list, html, allure), timeouts, screenshots/video on failure
Dockerfile, .dockerignore   run the suite inside the official Playwright Docker image
Jenkinsfile   declarative CI/CD pipeline (checkout → docker build → run tests → reports)
docs/         architecture diagram, screenshots, project documentation
```

## Setup
1. Install **Node.js (LTS)** and **Java** (Java is only needed for the Allure command line).
2. In the project folder:
   ```
   npm install
   npx playwright install chromium
   ```

## Run tests
| Command | Purpose |
|---|---|
| `npx playwright test` | run all 20 tests |
| `npx playwright test tests/ui` | run UI tests only |
| `npx playwright test tests/api` | run API tests only |
| `npx playwright test tests/ui/login.spec.js --project=chromium --headed` | run one file with the browser visible |
| `npx playwright show-report` | open the Playwright HTML report |

## Allure report
```
npx allure generate allure-results --clean -o allure-report
npx allure open allure-report
```
The report shows the test summary, pass/fail per test, steps (`test.step`), screenshots for every step,
failure screenshots, execution time and logs (stdout).

## Docker
```
docker build -t adactin-playwright .
docker run --name adactin-tests adactin-playwright
docker cp adactin-tests:/app/allure-results ./allure-results
```

## Jenkins (CI/CD)
1. Install the plugins: **Pipeline, Git, HTML Publisher** (Pipeline Stage View is nice to have).
2. New Item → **Pipeline** → *Pipeline script from SCM* → Git →
   `https://github.com/Aawaiz-Soomro/adactin-playwright-framework.git`, branch `*/main`, script path `Jenkinsfile`.
3. Docker Desktop must be running and `docker` must be on Jenkins' PATH.
4. **Build Now.** The pipeline also polls GitHub every 5 minutes (`pollSCM`), so a push triggers a build.

Pipeline stages: Checkout → Build Docker Image → Run UI + API Tests in Docker → Copy Results from Container →
Generate Allure Report → (post) publish Allure + Playwright HTML reports, archive screenshots/videos/log, remove container.

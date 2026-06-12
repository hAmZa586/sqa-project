# SQA Portfolio Automation Project

[![Python CI](https://github.com/hAmZa586/sqa-project/actions/workflows/python-app.yml/badge.svg)](https://github.com/hAmZa586/sqa-project/actions)

A polished internship-ready QA automation repository demonstrating professional UI and API testing practices.

## Project Summary

This repository contains:
- UI automation with Selenium and Page Object Model
- API automation using Python `requests`
- PyTest fixtures and reusable test design
- HTML report generation
- Dockerized test execution support
- GitHub Actions CI workflow

## Technologies

- Python 3.x
- Selenium 4
- pytest
- pytest-html
- requests
- webdriver-manager
 
 

## What this project demonstrates

- Reusable page objects and fixture-driven WebDriver setup
- API client wrapper with stable network mocking
- HTML report outputs
- Docker-based execution and CI pipeline readiness

## Repository structure

- `src/pages/login_page.py` — page object for login flow
- `src/utils/driver_factory.py` — browser driver factory
- `src/utils/api_client.py` — API client wrapper
- `src/tests/ui/test_login.py` — login tests for valid and invalid credentials
- `src/tests/ui/test_inventory.py` — inventory validation test
- `src/tests/ui/test_the_internet.py` — alternate website UI validation tests
- `src/tests/api/test_users_api.py` — API endpoint validation tests
- `src/tests/conftest.py` — shared test fixtures
- `docker/` — Docker build and compose for test execution
- `.github/workflows/python-app.yml` — CI pipeline

## Quick Start

1. Install dependencies:

```powershell
py -m pip install -r requirements.txt
```

2. Run the test suite:

```powershell
py -m pytest -q
```

3. (Optional) Generate a single-file HTML report:

```powershell
pytest --html=reports/report.html --self-contained-html
```

Demo scripts

You can use the convenience scripts under `scripts/` to run tests and open the HTML report:

```bash
./scripts/demo_run.sh   # Linux/macOS
```

```powershell
./scripts/demo_run.ps1 # Windows PowerShell
```

## Docker Execution (optional)

Build and run tests inside Docker:

```bash
docker compose up --build
```

## Video demo tips

- Start screen recording before running the tests
- Show the terminal command, browser execution, and the generated HTML report if you created one
- Record the project structure and a brief summary from this README

## Notes for LinkedIn

This project is now stronger for a portfolio showcase because it has better reporting, automated failure capture, CI configuration, and Docker-ready execution.

## Future enhancements

- add more UI flows and API scenarios
- add cross-browser coverage
- add data-driven tests with `pytest.mark.parametrize`
- add environment configuration for different test targets

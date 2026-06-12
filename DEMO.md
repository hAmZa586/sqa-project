Demo recording checklist
========================

Quick script and checklist for recording a short (2-4 minute) demo of this project.

1) Prep
- Ensure Chrome is installed and up-to-date.
- Close other distracting windows and increase terminal font size.
- Open the repo root in your editor and show `README.md` briefly.

2) Recording flow (scripted)
- Show repo structure and say: "This repo demonstrates UI and API tests with PyTest and Selenium."
- Explain Docker in one sentence: "Docker builds a reproducible environment that runs the same tests anywhere."
- Run the local test suite (fast):
  ```bash
  py -m pytest -q
  ```
  Narration: "Here the tests run locally; they exercise login and basic site flows and the API tests."
- Optionally run in Docker (impactful to show reproducibility):
  ```bash
  docker compose up --build
  ```
  Narration: "This runs the same tests inside a container so CI and teammates can reproduce results."
- Generate/open HTML report (if not auto-generated):
  ```bash
  pytest --html=reports/report.html --self-contained-html
  python -m webbrowser reports/report.html
  ```
  Show the report summary and open one test detail.

3) Closing lines
- Summarize what the repo demonstrates (POM, fixtures, API tests, reporting, Dockerized runs).

Tips
- If you want a failure demo, temporarily change one assertion and run to capture logs/screenshots; otherwise show green results for LinkedIn.

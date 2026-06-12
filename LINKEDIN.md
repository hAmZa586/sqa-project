Suggested LinkedIn post and demo notes

Title: Building an internship-ready QA automation portfolio

Summary:
- Added UI and API automated tests using Selenium, PyTest, and Requests
- Configured HTML reporting, screenshot capture on failure, and CI with GitHub Actions
- Dockerized test runner and demo script for easy playback

Demo steps (record in this order):
1. Show the repository structure and README
2. Run `demo_run.ps1` (or `py -m pytest --html=reports/report.html --self-contained-html`)
3. Switch to the browser showing `reports/report.html`
4. Open `reports/report.html` in the browser after test run
5. Highlight the screenshots saved under `src/reports/screenshots` for failed tests

Suggested post copy:
"Shared my QA automation portfolio project demonstrating end-to-end UI and API testing with PyTest and Selenium. The repo includes reporting with pytest-html, CI integration, Docker support, and screenshot capture on failures — perfect for internship interviews. Check it out: [link to repo]"

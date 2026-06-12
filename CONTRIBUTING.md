# Contributing

Thanks for checking out this project. A few quick guidelines if you want to contribute or adapt it for your demo:

- Run the tests locally before opening a PR: `py -m pytest -q`.
- Keep tests small and deterministic; prefer explicit waits in page objects.
- Use `scripts/demo_run.sh` or `scripts/demo_run.ps1` to generate the HTML report for demos.
- Add new tests under `src/tests/` with descriptive names and small scope.

If you're adding features, open a PR and include a short description of what the tests validate.

#!/usr/bin/env bash
set -euo pipefail

mkdir -p reports
echo "Running pytest and generating HTML report..."
pytest --html=reports/report.html --self-contained-html
echo "Opening report in default browser..."
python -m webbrowser "reports/report.html"

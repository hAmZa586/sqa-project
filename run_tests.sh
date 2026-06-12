#!/usr/bin/env bash
set -e
mkdir -p reports
pytest --html=reports/report.html --self-contained-html

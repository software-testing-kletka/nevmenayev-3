#!/usr/bin/env bash
# Прогон автотестов в Chrome и Firefox (аналог Selenium RC + WebDriver).
set -euo pipefail
cd "$(dirname "$0")"

python3 -m venv .venv 2>/dev/null || true
# shellcheck disable=SC1091
source .venv/bin/activate
pip install -q -r requirements.txt

mkdir -p results

echo "=== Chrome ==="
pytest tests/ -v --browser=chrome --html=results/report_chrome.html --self-contained-html

echo "=== Firefox ==="
pytest tests/ -v --browser=firefox --html=results/report_firefox.html --self-contained-html

echo "Готово. Отчёты: results/report_chrome.html, results/report_firefox.html"

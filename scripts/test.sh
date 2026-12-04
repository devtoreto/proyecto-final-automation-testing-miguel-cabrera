#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
.venv/bin/python -m pytest -v --html=reports/reporte.html --self-contained-html "$@"

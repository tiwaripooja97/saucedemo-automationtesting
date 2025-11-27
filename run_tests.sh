#!/usr/bin/env bash
set -e

# ensure virtualenv etc done by user
# Headless by default; to run visible set HEADLESS=0
export HEADLESS=${HEADLESS:-1}

# create outputs dir
mkdir -p outputs/screenshots outputs/data

# run pytest with html report
REPORT=outputs/report_$(date -u +%Y%m%dT%H%M%SZ).html
pytest -m "smoke or negative or data_extract" --html=${REPORT} --self-contained-html -n 1

echo "Report created: ${REPORT}"
echo "Outputs directory: outputs/"
Automates three scenarios for https://www.saucedemo.com/:
- Scenario 1 (Successful login) — tests/test_successful_login.py (marker: smoke)
- Scenario 2 (Failed login - locked out) — tests/test_failed_login.py (marker: negative)
- Scenario 3 (Extract inventory data, save to csv/json, logout) — tests/test_extract_data.py (marker: data_extract)

Generates HTML report and saves screenshots on failures in `outputs/screenshots/`. Extracted data saved in `outputs/data/`.

## Prerequisites
- Python 3.8 or higher
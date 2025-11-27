import os
import pytest
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from datetime import datetime

ROOT = os.path.dirname(__file__)
OUTPUT_DIR = os.path.join(ROOT, "outputs")
SCREENSHOT_DIR = os.path.join(OUTPUT_DIR, "screenshots")
DATA_DIR = os.path.join(OUTPUT_DIR, "data")

os.makedirs(SCREENSHOT_DIR, exist_ok=True)
os.makedirs(DATA_DIR, exist_ok=True)

HEADLESS = os.environ.get("HEADLESS", "1") == "1"  # set HEADLESS=0 to see browser

@pytest.fixture(scope="session")
def base_url():
    return "https://www.saucedemo.com/"

@pytest.fixture
def driver(request):
    """Create a Chrome driver using webdriver-manager so it runs on any machine."""
    options = Options()
    if HEADLESS:
        options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    # Use webdriver-manager to fetch correct chromedriver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    driver.implicitly_wait(5)

    yield driver

    driver.quit()

@pytest.fixture
def login_page(driver, base_url):
    from pages.login_page import LoginPage
    lp = LoginPage(driver, base_url)
    lp.load()
    return lp

@pytest.fixture
def inventory_page(driver):
    from pages.inventory_page import InventoryPage
    return InventoryPage(driver)

def _timestamp():
    return datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")

def _screenshot_name(nodeid):
    safe = nodeid.replace("::", "__").replace("/", "_")
    return f"{_timestamp()}__{safe}.png"

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Attach screenshot on failure and save path in report.longrepr for convenience."""
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        # try to access driver fixture from the test's fixturenames
        driver = item.funcargs.get("driver")
        if driver:
            fname = os.path.join(SCREENSHOT_DIR, _screenshot_name(item.nodeid))
            try:
                driver.save_screenshot(fname)
            except Exception:
                fname = None
            # add location to report (pytest-html will pick up captured logs)
            if fname:
                if not hasattr(rep, "extra"):
                    rep.extra = []
                # add file path to report (so user can find)
                rep.longrepr = f"{rep.longrepr}\nScreenshot: {fname}"

@pytest.fixture
def save_screenshot(driver):
    """Helper to save screenshot on demand."""
    def _save(name=None):
        name = name or f"{_timestamp()}.png"
        path = os.path.join(SCREENSHOT_DIR, name)
        driver.save_screenshot(path)
        return path
    return _save
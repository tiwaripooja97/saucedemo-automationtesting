import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
import os

@pytest.mark.data_extract
def test_extract_inventory_and_logout(driver, base_url, save_screenshot):
    login = LoginPage(driver, base_url)
    login.load()
    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    assert inventory.is_loaded(), "Inventory page did not load"

    # extract items
    items = inventory.extract_items()
    assert items, "No items extracted from inventory"

    # save items (CSV and JSON)
    csv_path, json_path = inventory.save_items(items)

    # add a screenshot of inventory for record
    screenshot_path = save_screenshot("inventory_page.png")

    # logout
    inventory.logout()

    # verify back on login page
    assert "saucedemo" in driver.current_url and "inventory" not in driver.current_url

    # sanity checks that files exist
    assert os.path.exists(csv_path), f"CSV file not found: {csv_path}"
    assert os.path.exists(json_path), f"JSON file not found: {json_path}"
    assert os.path.exists(screenshot_path), f"Screenshot not found: {screenshot_path}"
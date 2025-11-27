import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

@pytest.mark.smoke
def test_successful_login(driver, base_url):
    login = LoginPage(driver, base_url)
    login.load()
    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    assert inventory.is_loaded(), "User was not redirected to inventory page"
    assert inventory.logo_exists(), "App logo should exist on inventory page"
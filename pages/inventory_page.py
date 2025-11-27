from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os
import csv
import json
from datetime import datetime

class InventoryPage:
    APP_LOGO = (By.CLASS_NAME, "app_logo")
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    BURGER_MENU = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    def __init__(self, driver):
        self.driver = driver

    def is_loaded(self):
        return "inventory" in self.driver.current_url

    def logo_exists(self):
        try:
            return self.driver.find_element(*self.APP_LOGO).is_displayed()
        except Exception:
            return False

    def extract_items(self):
        """Return list of dicts: [{'name':..., 'price':...}, ...]"""
        names = self.driver.find_elements(*self.ITEM_NAMES)
        prices = self.driver.find_elements(*self.ITEM_PRICES)
        rows = []
        for n, p in zip(names, prices):
            rows.append({"name": n.text.strip(), "price": p.text.strip()})
        return rows

    def save_items(self, items, csv_path=None, json_path=None):
        ts = datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
        if csv_path is None:
            csv_path = os.path.join(os.getcwd(), "outputs", "data", f"inventory_{ts}.csv")
        if json_path is None:
            json_path = os.path.join(os.getcwd(), "outputs", "data", f"inventory_{ts}.json")

        # CSV
        with open(csv_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["name", "price"])
            writer.writeheader()
            for row in items:
                writer.writerow(row)

        # JSON
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(items, f, indent=2)

        return csv_path, json_path


def logout(self):
    # Wait for burger menu and click it
    WebDriverWait(self.driver, 5).until(
        EC.element_to_be_clickable(self.BURGER_MENU)
    ).click()

    # Wait for the sidebar to fully slide in and make logout visible
    WebDriverWait(self.driver, 5).until(
        EC.visibility_of_element_located(self.LOGOUT_LINK)
    )

    # Click logout
    WebDriverWait(self.driver, 5).until(
        EC.element_to_be_clickable(self.LOGOUT_LINK)
    ).click()


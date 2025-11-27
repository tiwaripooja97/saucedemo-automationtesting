from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    USER_FIELD = (By.ID, "user-name")
    PASS_FIELD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MSG = (By.CSS_SELECTOR, "h3[data-test='error']")

    def __init__(self, driver, base_url="https://www.saucedemo.com/"):
        self.driver = driver
        self.base_url = base_url

    def load(self):
        self.driver.get(self.base_url)
        WebDriverWait(self.driver, 5).until(
            EC.visibility_of_element_located(self.USER_FIELD)
        )

    def login(self, username, password):
        self.driver.find_element(*self.USER_FIELD).clear()
        self.driver.find_element(*self.USER_FIELD).send_keys(username)
        self.driver.find_element(*self.PASS_FIELD).clear()
        self.driver.find_element(*self.PASS_FIELD).send_keys(password)
        self.driver.find_element(*self.LOGIN_BUTTON).click()

    def get_error_text(self):
        try:
            return self.driver.find_element(*self.ERROR_MSG).text
        except Exception:
            return ""
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    """Page object for the Sauce Demo login page."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.username = (By.ID, "user-name")
        self.password = (By.ID, "password")
        self.login_btn = (By.ID, "login-button")
        self.error_message = (By.CSS_SELECTOR, "h3[data-test='error']")
        self.inventory_container = (By.CLASS_NAME, "inventory_list")

    def login(self, username, password):
        """Submit the login form without assuming success."""
        self.driver.find_element(*self.username).send_keys(username)
        self.driver.find_element(*self.password).send_keys(password)
        self.driver.find_element(*self.login_btn).click()

    def wait_for_inventory(self):
        """Wait for the inventory page to be visible after successful login."""
        self.wait.until(EC.url_contains("inventory"))
        self.wait.until(EC.presence_of_element_located(self.inventory_container))

    def get_error_message(self):
        return self.driver.find_element(*self.error_message).text

from selenium.webdriver.common.by import By

from pages.login_page import LoginPage
from utils.config import BASE_URL


def test_inventory_page_loads_after_login(driver):
    driver.get(BASE_URL)
    login_page = LoginPage(driver)
    login_page.login("standard_user", "secret_sauce")
    login_page.wait_for_inventory()

    items = driver.find_elements(By.CLASS_NAME, "inventory_item")
    assert len(items) >= 1
    assert "Swag Labs" in driver.title

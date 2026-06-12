import pytest

from pages.login_page import LoginPage
from utils.config import BASE_URL


def test_valid_login(driver):
    driver.get(BASE_URL)
    page = LoginPage(driver)
    page.login("standard_user", "secret_sauce")
    page.wait_for_inventory()
    assert "inventory" in driver.current_url


def test_invalid_login(driver):
    driver.get(BASE_URL)
    page = LoginPage(driver)
    page.login("locked_out_user", "secret_sauce")
    assert "Epic sadface" in page.get_error_message()


@pytest.mark.parametrize("password", ["wrong_password", "123456", "Password1!", ""])
def test_multiple_invalid_passwords(driver, password):
    """Try several incorrect passwords and assert the error message appears."""
    driver.get(BASE_URL)
    page = LoginPage(driver)
    page.login("standard_user", password)
    assert "Epic sadface" in page.get_error_message()

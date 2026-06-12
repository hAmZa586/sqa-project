from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from utils.config import OTHER_SITE_URL


def test_herokuapp_login_invalid(driver):
    driver.get(f"{OTHER_SITE_URL}/login")
    driver.find_element(By.ID, "username").send_keys("wrong_user")
    driver.find_element(By.ID, "password").send_keys("wrong_password")
    driver.find_element(By.CSS_SELECTOR, "button.radius").click()
    flash_text = driver.find_element(By.ID, "flash").text
    assert "Your username is invalid!" in flash_text


def test_herokuapp_checkboxes(driver):
    driver.get(f"{OTHER_SITE_URL}/checkboxes")
    checkboxes = driver.find_elements(By.CSS_SELECTOR, "#checkboxes input")
    assert len(checkboxes) == 2

    if not checkboxes[0].is_selected():
        checkboxes[0].click()
    assert checkboxes[0].is_selected()

    if checkboxes[1].is_selected():
        checkboxes[1].click()
    assert not checkboxes[1].is_selected()


def test_herokuapp_dropdown_selection(driver):
    """Verify selecting an option from the dropdown on The Internet site."""
    driver.get(f"{OTHER_SITE_URL}/dropdown")
    select_el = Select(driver.find_element(By.ID, "dropdown"))
    # The dropdown has options with values '' (default), '1', '2'
    select_el.select_by_value('1')
    selected = select_el.first_selected_option.get_attribute('value')
    assert selected == '1'

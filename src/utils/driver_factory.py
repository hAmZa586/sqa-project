"""Utility module for Selenium WebDriver creation and configuration."""

import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


def create_driver():
    """Create and return a configured Chrome WebDriver instance.

    This helper uses webdriver-manager to install the matching ChromeDriver and
    ensures the executable path is stable for Windows environments.
    """
    installed_path = ChromeDriverManager().install()
    if os.path.basename(installed_path).lower() != "chromedriver.exe":
        installed_path = os.path.join(os.path.dirname(installed_path), "chromedriver.exe")

    service = Service(installed_path)
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    driver.implicitly_wait(5)
    return driver

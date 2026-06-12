"""Utility module for Selenium WebDriver creation and configuration."""

import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


def create_driver():
    """Create and return a configured Chrome WebDriver instance.

    This helper uses webdriver-manager to install the matching ChromeDriver and
    ensures the executable path is stable for Windows environments.
    In CI environments with Chromium installed, it uses the system binary in headless mode.
    """
    options = Options()
    
    # Detect if running in CI (GitHub Actions) and use headless + other CI options
    if os.getenv('CI') or os.getenv('GITHUB_ACTIONS'):
        options.add_argument('--headless')
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--disable-gpu')
        # Use system Chromium if available
        if os.path.exists('/usr/bin/chromium-browser'):
            options.binary_location = '/usr/bin/chromium-browser'
    
    options.add_argument('--disable-blink-features=AutomationControlled')
    
    installed_path = ChromeDriverManager().install()
    if os.name == 'nt':  # Windows
        if os.path.basename(installed_path).lower() != "chromedriver.exe":
            installed_path = os.path.join(os.path.dirname(installed_path), "chromedriver.exe")

    service = Service(installed_path)
    driver = webdriver.Chrome(service=service, options=options)
    driver.maximize_window()
    driver.implicitly_wait(5)
    return driver

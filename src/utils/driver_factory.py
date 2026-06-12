"""Utility module for Selenium WebDriver creation and configuration."""

import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


def create_driver():
    """Create and return a configured Chrome WebDriver instance.

    On local machines: uses webdriver-manager to install matching ChromeDriver.
    On CI (GitHub Actions): uses system Chromium and chromedriver in headless mode.
    """
    options = Options()
    
    # Detect if running in CI (GitHub Actions)
    is_ci = os.getenv('CI') or os.getenv('GITHUB_ACTIONS')
    
    if is_ci:
        # CI environment: use system Chromium and chromedriver
        options.add_argument('--headless=new')
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--disable-gpu')
        options.binary_location = '/usr/bin/chromium-browser'
        # Use system chromedriver installed via apt
        service = Service('/usr/bin/chromedriver')
        driver = webdriver.Chrome(service=service, options=options)
    else:
        # Local environment: use webdriver-manager for automatic driver management
        installed_path = ChromeDriverManager().install()
        if os.name == 'nt':  # Windows
            if os.path.basename(installed_path).lower() != "chromedriver.exe":
                installed_path = os.path.join(os.path.dirname(installed_path), "chromedriver.exe")
        
        service = Service(installed_path)
        driver = webdriver.Chrome(service=service, options=options)
        driver.maximize_window()
    
    driver.implicitly_wait(5)
    return driver

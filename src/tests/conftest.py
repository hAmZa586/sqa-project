import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
from utils.driver_factory import create_driver


@pytest.fixture()
def driver():
    """Create and yield a WebDriver instance for UI tests."""
    driver = create_driver()
    yield driver
    driver.quit()

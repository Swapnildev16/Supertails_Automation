# conftest.py
import pytest
from core.driver_manager import DriverManager

@pytest.fixture(scope="session")
def driver():
    manager = DriverManager()
    driver = manager.start_driver()
    yield driver
    manager.stop_driver()

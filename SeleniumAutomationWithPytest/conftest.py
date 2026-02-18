import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture(scope="module")
def driver():
    """
    This fixture sets up the Chrome WebDriver,
    yields it to the test functions, and quits the driver
    after the tests in the module are complete.
    """
    # Install and set up the Chrome driver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    yield driver
    # Teardown: close the browser after all tests in the module are run
    driver.quit()
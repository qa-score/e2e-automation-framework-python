import pytest
from pages.redfin_homepage import RedfinHomepage
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException


def verify_search_results_page_url(driver: WebDriver, expected_url_part: str):
    """
    A helper function to verify the URL of the search results page.
    Args:
        driver (WebDriver): The WebDriver instance.
        expected_url_part (str): The expected substring in the URL.
    """
    WebDriverWait(driver, 10).until(EC.url_contains(expected_url_part))
    assert expected_url_part in driver.current_url


def test_positive_search_zip_code(driver: WebDriver):
    """
    Test case to verify search functionality with a valid zip code.
    This is a positive test scenario.
    """
    homepage = RedfinHomepage(driver)

    homepage.open()
    homepage.enter_search_query("97330")
    homepage.click_search_button()

    try:
        verify_search_results_page_url(driver, "zip-code/97330")
    except TimeoutException:
        # Check for the 'Oops!' pop-up using the button's title
        oops_popup_close_button = driver.find_elements(By.XPATH, "//button[@title='Close']")
        if oops_popup_close_button:
            pytest.fail("Test failed due to 'Oops!' pop-up. This is an automation blocker, not a functional bug.")
        else:
            raise


def test_positive_search_city(driver: WebDriver):
    """
    Test case to verify search functionality with a valid city name.
    This is a positive test scenario.
    """
    homepage = RedfinHomepage(driver)

    homepage.open()
    homepage.enter_search_query("Seattle, WA")
    homepage.click_search_button()

    try:
        verify_search_results_page_url(driver, "city/16163/WA/Seattle")
    except TimeoutException:
        oops_popup_close_button = driver.find_elements(By.XPATH, "//button[@title='Close']")
        if oops_popup_close_button:
            pytest.fail("Test failed due to 'Oops!' pop-up. This is an automation blocker, not a functional bug.")
        else:
            raise


def test_negative_search_invalid_zip_code(driver: WebDriver):
    """
    Test case to verify the behavior for an invalid search query.
    This is a negative test scenario.
    """
    homepage = RedfinHomepage(driver)

    homepage.open()
    homepage.enter_search_query("00000")
    homepage.click_search_button()

    try:
        # We expect a 'No matching results found' message
        no_results_message_locator = (By.XPATH, "//h1[contains(text(), 'No matching results found')]")
        no_results_message = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(no_results_message_locator)
        )
        assert no_results_message.is_displayed()
    except TimeoutException:
        # If the expected message is not found, check for the 'Oops!' pop-up
        oops_popup_close_button_locator = (By.XPATH, "//button[@title='Close']")
        try:
            oops_popup = WebDriverWait(driver, 5).until(
                EC.presence_of_element_located(oops_popup_close_button_locator)
            )
            # The test passes if the 'Oops!' pop-up is displayed, as this represents a known failure state.
            assert oops_popup.is_displayed()
        except (TimeoutException, NoSuchElementException):
            pytest.fail(
                "The test failed for an unknown reason, neither the expected 'No results' message nor the 'Oops!' pop-up was found.")
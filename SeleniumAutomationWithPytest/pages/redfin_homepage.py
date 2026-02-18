from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class RedfinHomepage:
    """Page Object for the Redfin homepage."""

    # Locators
    URL = "https://www.redfin.com"
    SEARCH_INPUT_ID = "search-box-input"
    SEARCH_BUTTON_CLASS = "SearchButton"

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def open(self):
        """Navigates to the Redfin homepage and waits for the search bar to be present."""
        self.driver.get(self.URL)
        # Wait for the search input element to be present before returning
        self.wait.until(EC.presence_of_element_located((By.ID, self.SEARCH_INPUT_ID)))

    def enter_search_query(self, query: str):
        """
        Enters a search query (zip code or city) into the search bar.

        Args:
            query (str): The search term to enter.
        """
        search_input = self.wait.until(EC.presence_of_element_located((By.ID, self.SEARCH_INPUT_ID)))
        search_input.clear()
        search_input.send_keys(query)

    def click_search_button(self):
        """Clicks the search button to initiate the search."""
        search_button = self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, self.SEARCH_BUTTON_CLASS)))
        search_button.click()
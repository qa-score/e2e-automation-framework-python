# Redfin Automation Assessment

### Project Overview
This project contains an automated test framework for the Redfin website's search functionality, addressing the requirements of the QA Engineer Take-Home Assessment. The solution includes two distinct frameworks to demonstrate resilience and comprehensive testing.

Initially, I developed a **UI automation framework** using Selenium to replicate the user's interaction with the website's front end. However, a significant and persistent blocker was encountered: the Redfin website intermittently displayed an "Oops! An error occurred while searching." pop-up during automated runs, a behavior that was not reproducible during manual testing. This indicated the website's anti-automation measures were impacting the UI tests.

To overcome this challenge and provide a robust solution, I developed a second framework based on **API testing**. This approach validates the same search functionality at the backend API level, which is more reliable, faster, and not affected by the website's anti-bot measures.

By providing both frameworks, the project showcases my ability to:
- Build a standard UI automation framework.
- Debug and identify the root cause of automation blockers.
- Propose and implement a robust, alternative solution (API testing) to validate the same functionality.

<br>

***

### Dependencies
The project uses the following dependencies, all listed in the `requirements.txt` file.

- `selenium`: The browser automation library for UI tests.
- `pytest`: The testing framework used for both UI and API tests.
- `webdriver-manager`: A tool to automatically manage browser drivers (e.g., ChromeDriver) for UI tests.
- `requests`: A library for making HTTP requests for API tests.

<br>

***

### Setup Instructions
1.  **Clone or Unzip:** Begin by either cloning the project from its repository or unzipping the provided folder.
2.  **Install Dependencies:** Navigate to the project's root directory in your terminal and install all required libraries using the following command. This single command will set up the environment for both test frameworks.
    ```bash
    pip install -r requirements.txt
    ```

<br>

***

### Test Execution
You can run the tests for each framework independently.

#### To Run UI and API Tests (Selenium)
The UI tests are located in the `test_cases/` folder.
```bash
  pytest test_cases/test_redfin_search.py
  pytest test_cases/test_redfin_api.py
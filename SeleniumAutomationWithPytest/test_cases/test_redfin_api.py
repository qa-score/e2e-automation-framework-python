import pytest
import requests

BASE_URL = "https://www.redfin.com/stingray/api/builder-boost/dma-region/zip"


def test_search_by_zip_code_positive():
    """Test case to verify search functionality with a valid zip code."""
    zip_code = "97415"
    url = f"{BASE_URL}/{zip_code}"

    response = requests.get(url)

    # Assertions
    assert response.status_code == 200

    # The response is a bit unusual, with '}{}&&' in the middle.
    # We need to clean it to parse as JSON.
    try:
        clean_content = response.text.split("&&")[1]
        data = response.json()
        assert data['errorMessage'] == "Success"
        assert data['resultCode'] == 0
        assert data['payload'] == ["200813"]

    except (IndexError, requests.exceptions.JSONDecodeError, KeyError):
        pytest.fail("Failed to parse the response or validate its content.")


def test_search_by_city_positive():
    """Test case to verify search functionality with a valid city ID."""
    city_id = "6/1073/county"  # This corresponds to a valid city/county search
    url = f"https://www.redfin.com/stingray/api/builder-boost/{city_id}"

    response = requests.get(url)

    # Assertions
    assert response.status_code == 200

    # The response is a bit unusual, with '}{}&&' in the middle.
    # We need to clean it to parse as JSON.
    try:
        clean_content = response.text.split("&&")[1]
        data = response.json()
        assert data['errorMessage'] == "Success"
        assert data['resultCode'] == 0
        assert data['payload'] == "Baltimore City"

    except (IndexError, requests.exceptions.JSONDecodeError, KeyError):
        pytest.fail("Failed to parse the response or validate its content.")


def test_search_invalid_input_negative():
    """Test case to verify the behavior for an invalid search query."""
    invalid_zip = "00000"
    url = f"{BASE_URL}/{invalid_zip}"

    response = requests.get(url)

    # For a negative case, we expect a 204 No Content status code,
    # or an error message if the API returns one.
    assert response.status_code == 204
    assert not response.content  # The response body should be empty
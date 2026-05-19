from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from tests.conftest import TIMEOUT
from tests.locators import SEARCH_INPUT, SEARCH_SUBMIT


def test_uc02_search_field_visible(driver, base_url):
    driver.get(base_url)
    field = WebDriverWait(driver, TIMEOUT).until(
        EC.visibility_of_element_located((By.XPATH, SEARCH_INPUT))
    )
    assert field.is_enabled()


def test_uc02_search_accepts_input(driver, base_url):
    query = "гусь"
    driver.get(base_url)
    field = WebDriverWait(driver, TIMEOUT).until(
        EC.element_to_be_clickable((By.XPATH, SEARCH_INPUT))
    )
    field.clear()
    field.send_keys(query)
    assert field.get_attribute("value") == query


def test_uc02_search_returns_results(driver, base_url):
    query = "гусь"
    driver.get(base_url)
    field = WebDriverWait(driver, TIMEOUT).until(
        EC.element_to_be_clickable((By.XPATH, SEARCH_INPUT))
    )
    field.clear()
    field.send_keys(query)

    submit = driver.find_elements(By.XPATH, SEARCH_SUBMIT)
    if submit:
        submit[0].click()
    else:
        field.send_keys(Keys.RETURN)

    WebDriverWait(driver, TIMEOUT).until(
        lambda d: d.current_url != base_url.rstrip("/")
        or query.lower() in d.page_source.lower()
    )
    assert query.lower() in driver.page_source.lower() or "search" in driver.current_url.lower()

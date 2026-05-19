from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from tests.conftest import TIMEOUT
from tests.locators import SEARCH_INPUT, SEARCH_SCOPE_TOPICS


def test_uc07_search_scope_topics_present(driver, base_url):
    driver.get(base_url)
    WebDriverWait(driver, TIMEOUT).until(
        EC.presence_of_element_located((By.TAG_NAME, "body"))
    )
    scopes = driver.find_elements(By.XPATH, SEARCH_SCOPE_TOPICS)
    assert scopes, "Search scope option 'Темы' not found"
    assert any("Темы" in (el.text or el.get_attribute("value") or "") for el in scopes)


def test_uc07_search_form_is_accessible(driver, base_url):
    driver.get(base_url)
    field = WebDriverWait(driver, TIMEOUT).until(
        EC.presence_of_element_located((By.XPATH, SEARCH_INPUT))
    )
    assert field.is_displayed()
    assert field.is_enabled()

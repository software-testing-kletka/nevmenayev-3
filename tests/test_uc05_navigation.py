from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from tests.conftest import TIMEOUT
from tests.locators import NAV_TOPICS


def test_uc05_nav_topics_link_exists(driver, base_url):
    driver.get(base_url)
    WebDriverWait(driver, TIMEOUT).until(
        EC.presence_of_element_located((By.TAG_NAME, "body"))
    )
    links = driver.find_elements(By.XPATH, NAV_TOPICS)
    assert links


def test_uc05_nav_topics_link_is_valid(driver, base_url):
    driver.get(base_url)
    WebDriverWait(driver, TIMEOUT).until(
        EC.presence_of_element_located((By.TAG_NAME, "body"))
    )
    link = driver.find_element(By.XPATH, NAV_TOPICS)
    href = link.get_attribute("href")
    assert href and href.startswith("http")


def test_uc05_navigate_to_topics(driver, base_url):
    driver.get(base_url)
    link = WebDriverWait(driver, TIMEOUT).until(
        EC.element_to_be_clickable((By.XPATH, NAV_TOPICS))
    )
    link.click()
    WebDriverWait(driver, TIMEOUT).until(
        lambda d: d.current_url != base_url.rstrip("/")
    )
    assert "yaplakal" in driver.current_url.lower()

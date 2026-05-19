from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from tests.conftest import TIMEOUT
from tests.locators import LOGO, NEWS_HEADINGS


def test_uc01_page_loads(driver, base_url):
    driver.get(base_url)
    WebDriverWait(driver, TIMEOUT).until(
        EC.presence_of_element_located((By.TAG_NAME, "body"))
    )
    assert "yaplakal" in driver.current_url.lower()


def test_uc01_page_title_contains_site_name(driver, base_url):
    driver.get(base_url)
    WebDriverWait(driver, TIMEOUT).until(lambda d: bool(d.title))
    assert "яплакал" in driver.title.lower() or "yaplakal" in driver.title.lower()


def test_uc01_news_headings_present(driver, base_url):
    driver.get(base_url)
    headings = WebDriverWait(driver, TIMEOUT).until(
        EC.presence_of_all_elements_located((By.XPATH, NEWS_HEADINGS))
    )
    assert len(headings) >= 3


def test_uc01_logo_or_home_link(driver, base_url):
    driver.get(base_url)
    WebDriverWait(driver, TIMEOUT).until(
        EC.presence_of_element_located((By.TAG_NAME, "body"))
    )
    assert driver.find_elements(By.XPATH, LOGO)

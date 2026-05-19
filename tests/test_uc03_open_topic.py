from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from tests.conftest import TIMEOUT
from tests.locators import FIRST_POST_LINK, NEWS_HEADINGS


def test_uc03_first_post_link_has_href(driver, base_url):
    driver.get(base_url)
    WebDriverWait(driver, TIMEOUT).until(
        EC.presence_of_all_elements_located((By.XPATH, NEWS_HEADINGS))
    )
    link = driver.find_element(By.XPATH, FIRST_POST_LINK)
    href = link.get_attribute("href")
    assert href and href.startswith("http")


def test_uc03_clicking_post_opens_topic(driver, base_url):
    driver.get(base_url)
    WebDriverWait(driver, TIMEOUT).until(
        EC.presence_of_all_elements_located((By.XPATH, NEWS_HEADINGS))
    )
    link = WebDriverWait(driver, TIMEOUT).until(
        EC.element_to_be_clickable((By.XPATH, FIRST_POST_LINK))
    )
    expected_url = link.get_attribute("href")
    link.click()
    WebDriverWait(driver, TIMEOUT).until(lambda d: d.current_url != base_url.rstrip("/"))
    assert driver.current_url.rstrip("/") == expected_url.rstrip("/")

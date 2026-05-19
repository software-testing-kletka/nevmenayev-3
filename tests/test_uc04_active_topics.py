from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from tests.conftest import TIMEOUT
from tests.locators import ACTIVE_TOPICS_HEADER, ACTIVE_TOPICS_LINKS


def test_uc04_active_topics_block_present(driver, base_url):
    driver.get(base_url)
    header = WebDriverWait(driver, TIMEOUT).until(
        EC.presence_of_element_located((By.XPATH, ACTIVE_TOPICS_HEADER))
    )
    assert "Активные темы" in header.text or "Активные темы" in driver.page_source


def test_uc04_active_topics_have_links(driver, base_url):
    driver.get(base_url)
    WebDriverWait(driver, TIMEOUT).until(
        EC.presence_of_element_located((By.XPATH, ACTIVE_TOPICS_HEADER))
    )
    links = driver.find_elements(By.XPATH, ACTIVE_TOPICS_LINKS)
    assert len(links) >= 3


def test_uc04_active_topic_link_leads_to_topic(driver, base_url):
    driver.get(base_url)
    WebDriverWait(driver, TIMEOUT).until(
        EC.presence_of_element_located((By.XPATH, ACTIVE_TOPICS_HEADER))
    )
    links = driver.find_elements(By.XPATH, ACTIVE_TOPICS_LINKS)
    assert links
    href = links[0].get_attribute("href")
    assert href and "yaplakal" in href

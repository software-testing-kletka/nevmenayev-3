"""UC-04: Просмотр блока «Активные темы»."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from tests.locators import XPATH_ACTIVE_TOPIC_LINKS, XPATH_ACTIVE_TOPICS_HEADER


def test_uc04_active_topics_section(driver, base_url):
    driver.get(base_url)
    header = WebDriverWait(driver, 60).until(
        EC.presence_of_element_located((By.XPATH, XPATH_ACTIVE_TOPICS_HEADER))
    )
    driver.execute_script(
        "arguments[0].scrollIntoView({block: 'center'});", header
    )
    assert "Активные темы" in header.text or "Активные темы" in driver.page_source


def test_uc04_active_topics_have_links(driver, base_url):
    driver.get(base_url)
    WebDriverWait(driver, 60).until(
        EC.presence_of_element_located((By.XPATH, XPATH_ACTIVE_TOPICS_HEADER))
    )
    links = driver.find_elements(By.XPATH, XPATH_ACTIVE_TOPIC_LINKS)
    assert len(links) >= 1, "В блоке активных тем должны быть ссылки"

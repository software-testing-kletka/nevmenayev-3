"""UC-05: Навигация по разделу «Темы»."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from tests.locators import XPATH_NAV_TOPICS


def test_uc05_navigate_to_topics(driver, base_url):
    driver.get(base_url)
    nav = WebDriverWait(driver, 60).until(
        EC.element_to_be_clickable((By.XPATH, XPATH_NAV_TOPICS))
    )
    nav.click()
    WebDriverWait(driver, 60).until(
        lambda d: d.current_url != base_url.rstrip("/") or "тем" in d.page_source.lower()
    )
    assert len(driver.page_source) > 2000

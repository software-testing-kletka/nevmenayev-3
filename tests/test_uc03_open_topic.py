"""UC-03: Открытие темы / новости из ленты."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from tests.locators import XPATH_FIRST_NEWS_LINK, XPATH_MAIN_HEADINGS


def test_uc03_open_first_news_topic(driver, base_url):
    driver.get(base_url)
    WebDriverWait(driver, 60).until(
        EC.presence_of_all_elements_located((By.XPATH, XPATH_MAIN_HEADINGS))
    )
    link = WebDriverWait(driver, 60).until(
        EC.element_to_be_clickable((By.XPATH, XPATH_FIRST_NEWS_LINK))
    )
    title_before = link.text.strip()
    href = link.get_attribute("href")
    assert href, "У ссылки на новость должен быть href"

    link.click()
    WebDriverWait(driver, 60).until(lambda d: d.current_url != base_url.rstrip("/"))

    assert len(driver.page_source) > 3000
    if title_before:
        assert (
            title_before[:20].lower() in driver.page_source.lower()
            or "yaplakal" in driver.current_url.lower()
        )

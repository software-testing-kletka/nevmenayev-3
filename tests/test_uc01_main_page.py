"""UC-01: Просмотр главной страницы ленты новостей."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from tests.locators import (
    XPATH_BODY_HAS_CONTENT,
    XPATH_MAIN_HEADINGS,
    XPATH_PAGE_LOGO_OR_HOME,
)


def test_uc01_main_page_loads(driver, base_url):
    driver.get(base_url)
    WebDriverWait(driver, 60).until(
        EC.presence_of_element_located((By.XPATH, XPATH_BODY_HAS_CONTENT))
    )
    assert "yaplakal" in driver.current_url.lower()


def test_uc01_main_page_has_news_headings(driver, base_url):
    driver.get(base_url)
    headings = WebDriverWait(driver, 60).until(
        EC.presence_of_all_elements_located((By.XPATH, XPATH_MAIN_HEADINGS))
    )
    assert len(headings) >= 3, "На главной должно быть несколько заголовков новостей"


def test_uc01_logo_or_home_link_present(driver, base_url):
    driver.get(base_url)
    links = driver.find_elements(By.XPATH, XPATH_PAGE_LOGO_OR_HOME)
    assert links, "Должна присутствовать ссылка на главную / логотип"

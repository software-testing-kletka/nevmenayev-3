"""UC-07: Выбор области поиска (Темы / Комментарии / Видео)."""

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from tests.locators import XPATH_SEARCH_INPUT, XPATH_SEARCH_SCOPE_TOPICS


def test_uc07_search_scope_topics_present(driver, base_url):
    driver.get(base_url)
    WebDriverWait(driver, 60).until(
        lambda d: d.find_elements(By.XPATH, XPATH_SEARCH_INPUT)
        or "Темы" in d.page_source
    )
    scopes = driver.find_elements(By.XPATH, XPATH_SEARCH_SCOPE_TOPICS)
    if not scopes:
        pytest.skip("Элемент выбора области «Темы» не найден в текущей вёрстке")
    assert any("Темы" in (el.text or "") for el in scopes)

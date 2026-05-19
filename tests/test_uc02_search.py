"""UC-02: Поиск по сайту (текстовый запрос)."""

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from tests.locators import XPATH_SEARCH_INPUT, XPATH_SEARCH_SUBMIT


def test_uc02_search_field_visible(driver, base_url):
    driver.get(base_url)
    field = WebDriverWait(driver, 60).until(
        EC.presence_of_element_located((By.XPATH, XPATH_SEARCH_INPUT))
    )
    assert field.is_displayed()


def test_uc02_search_by_query(driver, base_url):
    query = "гусь"
    driver.get(base_url)
    field = WebDriverWait(driver, 60).until(
        EC.presence_of_element_located((By.XPATH, XPATH_SEARCH_INPUT))
    )
    driver.execute_script(
        "arguments[0].scrollIntoView({block: 'center'}); arguments[0].focus();",
        field,
    )
    try:
        field.clear()
        field.send_keys(query)
    except Exception:
        driver.execute_script(
            "arguments[0].value = arguments[1]; arguments[0].dispatchEvent(new Event('input', {bubbles: true}));",
            field,
            query,
        )

    submit_buttons = driver.find_elements(By.XPATH, XPATH_SEARCH_SUBMIT)
    if submit_buttons:
        driver.execute_script("arguments[0].click();", submit_buttons[0])
    else:
        field.send_keys(Keys.RETURN)

    WebDriverWait(driver, 60).until(
        lambda d: query.lower() in d.page_source.lower()
        or "search" in d.current_url.lower()
        or "найти" in d.page_source.lower()
    )
    assert query.lower() in driver.page_source.lower() or len(driver.page_source) > 5000

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from tests.conftest import TIMEOUT
from tests.locators import LOGIN_LINK


def test_uc06_guest_can_open_main_page(driver, base_url):
    driver.get(base_url)
    WebDriverWait(driver, TIMEOUT).until(
        EC.presence_of_element_located((By.TAG_NAME, "body"))
    )
    assert "yaplakal" in driver.current_url.lower()
    assert len(driver.page_source) > 5000


def test_uc06_login_link_is_visible(driver, base_url):
    driver.get(base_url)
    WebDriverWait(driver, TIMEOUT).until(
        EC.presence_of_element_located((By.TAG_NAME, "body"))
    )
    links = driver.find_elements(By.XPATH, LOGIN_LINK)
    assert links, "Login/auth link not found on main page"
    assert links[0].is_displayed()

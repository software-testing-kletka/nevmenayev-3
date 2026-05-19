"""Общая конфигурация pytest и фикстуры WebDriver (Firefox / Chrome)."""

import os
from datetime import datetime

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager

BASE_URL = os.environ.get("YAPLAKAL_URL", "http://www.yaplakal.com/")
IMPLICIT_WAIT = int(os.environ.get("SELENIUM_IMPLICIT_WAIT", "10"))
PAGE_LOAD_TIMEOUT = int(os.environ.get("SELENIUM_PAGE_LOAD_TIMEOUT", "60"))


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default=os.environ.get("BROWSER", "chrome"),
        choices=["chrome", "firefox"],
        help="Браузер для прогона: chrome или firefox",
    )


@pytest.fixture(scope="session")
def browser_name(pytestconfig):
    return pytestconfig.getoption("--browser")


@pytest.fixture
def driver(browser_name):
    if browser_name == "firefox":
        options = FirefoxOptions()
        options.set_preference("dom.webdriver.enabled", True)
        options.set_preference("useAutomationExtension", False)
        service = FirefoxService(GeckoDriverManager().install())
        browser = webdriver.Firefox(service=service, options=options)
    else:
        options = ChromeOptions()
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_argument("--start-maximized")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        service = ChromeService(ChromeDriverManager().install())
        browser = webdriver.Chrome(service=service, options=options)

    browser.implicitly_wait(IMPLICIT_WAIT)
    browser.set_page_load_timeout(PAGE_LOAD_TIMEOUT)
    yield browser
    browser.quit()


@pytest.fixture
def base_url():
    return BASE_URL


def pytest_html_report_title(report):
    report.title = "ЯПлакалъ — отчёт Selenium (вариант 2324)"


def pytest_configure(config):
    if not config.option.htmlpath:
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        browser = config.getoption("--browser")
        config.option.htmlpath = os.path.join(
            "results", f"report_{browser}_{ts}.html"
        )

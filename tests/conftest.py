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
TIMEOUT = 30
PAGE_LOAD = 60


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default=os.environ.get("BROWSER", "chrome"),
        choices=["chrome", "firefox"],
    )


@pytest.fixture(scope="session")
def browser_name(pytestconfig):
    return pytestconfig.getoption("--browser")


@pytest.fixture
def driver(browser_name):
    if browser_name == "firefox":
        opts = FirefoxOptions()
        svc = FirefoxService(GeckoDriverManager().install())
        d = webdriver.Firefox(service=svc, options=opts)
    else:
        opts = ChromeOptions()
        opts.add_argument("--disable-blink-features=AutomationControlled")
        opts.add_argument("--start-maximized")
        opts.add_experimental_option("excludeSwitches", ["enable-automation"])
        svc = ChromeService(ChromeDriverManager().install())
        d = webdriver.Chrome(service=svc, options=opts)

    d.implicitly_wait(10)
    d.set_page_load_timeout(PAGE_LOAD)
    yield d
    d.quit()


@pytest.fixture
def base_url():
    return BASE_URL


def pytest_html_report_title(report):
    report.title = "ЯПлакалъ — Selenium, вариант 2324"


def pytest_configure(config):
    try:
        if not getattr(config.option, "htmlpath", None):
            ts = datetime.now().strftime("%Y%m%d_%H%M%S")
            browser = getattr(config.option, "browser", "chrome") or "chrome"
            config.option.htmlpath = os.path.join(
                "results", f"report_{browser}_{ts}.html"
            )
    except Exception:
        pass

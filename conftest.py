import pytest

from selenium import webdriver

from constants import SAMOKAT_HOME_URL
from pages.main_page import MainPage


@pytest.fixture
def driver():
    browser = webdriver.Firefox()

    try:
        browser.set_window_size(1280, 900)
        main_page = MainPage(browser)
        main_page.open(SAMOKAT_HOME_URL)
        main_page.accept_cookies()
        yield browser
    finally:
        browser.quit()
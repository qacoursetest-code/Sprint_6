import pytest

from selenium import webdriver
from pages.main_page import MainPage


@pytest.fixture
def driver():
    browser = webdriver.Firefox()

    try:
        browser.set_window_size(1280, 900)
        browser.get('https://qa-scooter.education-services.ru')
        MainPage(browser).accept_cookies()
        yield browser
    finally:
        browser.quit()


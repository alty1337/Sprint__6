import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options


FIREFOX_PATH = r"C:\Program Files\Mozilla Firefox\firefox.exe"


@pytest.fixture
def driver():
    options = Options()
    options.binary_location = FIREFOX_PATH

    driver = webdriver.Firefox(options=options)
    driver.maximize_window()

    yield driver

    driver.quit()
